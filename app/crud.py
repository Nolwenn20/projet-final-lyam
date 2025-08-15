from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from typing import List, Optional
from datetime import datetime
import uuid
from app.models import User, Transaction, Service, TauxChange, TransactionLog, AlerteActivite
from app.schemas import (
    UserCreate, UserUpdate, TransactionCreate, TransactionUpdate, 
    ServiceCreate, TauxChangeCreate, TransactionLogCreate, AlerteActiviteCreate,
    TransactionFilter
)
from app.auth import get_password_hash

# User CRUD
def get_user(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user: UserCreate) -> User:
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        nom=user.nom,
        prenom=user.prenom,
        telephone=user.telephone,
        role=user.role,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_user, field, value)
        db.commit()
        db.refresh(db_user)
    return db_user

# Service CRUD
def get_services(db: Session, skip: int = 0, limit: int = 100) -> List[Service]:
    return db.query(Service).filter(Service.is_active == True).offset(skip).limit(limit).all()

def get_service(db: Session, service_id: int) -> Optional[Service]:
    return db.query(Service).filter(Service.id == service_id).first()

def create_service(db: Session, service: ServiceCreate) -> Service:
    db_service = Service(**service.dict())
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service

# Taux de Change CRUD
def get_taux_change_actuel(db: Session, devise_source: str, devise_destination: str) -> Optional[TauxChange]:
    return db.query(TauxChange).filter(
        and_(
            TauxChange.devise_source == devise_source,
            TauxChange.devise_destination == devise_destination,
            TauxChange.is_active == True
        )
    ).order_by(TauxChange.date_effective.desc()).first()

def create_taux_change(db: Session, taux: TauxChangeCreate) -> TauxChange:
    # Désactiver les anciens taux pour cette paire de devises
    db.query(TauxChange).filter(
        and_(
            TauxChange.devise_source == taux.devise_source,
            TauxChange.devise_destination == taux.devise_destination
        )
    ).update({"is_active": False})
    
    db_taux = TauxChange(**taux.dict())
    db.add(db_taux)
    db.commit()
    db.refresh(db_taux)
    return db_taux

# Transaction CRUD
def generate_transaction_number() -> str:
    """Générer un numéro de transaction unique"""
    return f"TXN-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

def calculate_received_amount(montant_envoye: float, taux: float, commission: float) -> float:
    """Calculer le montant reçu après conversion et commission"""
    return (montant_envoye * taux) - commission

def get_transactions(
    db: Session, 
    filters: TransactionFilter = None,
    skip: int = 0, 
    limit: int = 100
) -> List[Transaction]:
    query = db.query(Transaction)
    
    if filters:
        if filters.client_id:
            query = query.filter(Transaction.client_id == filters.client_id)
        if filters.agent_id:
            query = query.filter(Transaction.agent_id == filters.agent_id)
        if filters.service_id:
            query = query.filter(Transaction.service_id == filters.service_id)
        if filters.statut:
            query = query.filter(Transaction.statut == filters.statut)
        if filters.pays_destination:
            query = query.filter(Transaction.pays_destination.ilike(f"%{filters.pays_destination}%"))
        if filters.devise_source:
            query = query.filter(Transaction.devise_source == filters.devise_source)
        if filters.devise_destination:
            query = query.filter(Transaction.devise_destination == filters.devise_destination)
        if filters.date_debut:
            query = query.filter(Transaction.created_at >= filters.date_debut)
        if filters.date_fin:
            query = query.filter(Transaction.created_at <= filters.date_fin)
        if filters.montant_min:
            query = query.filter(Transaction.montant_envoye >= filters.montant_min)
        if filters.montant_max:
            query = query.filter(Transaction.montant_envoye <= filters.montant_max)
    
    return query.order_by(Transaction.created_at.desc()).offset(skip).limit(limit).all()

def get_transaction(db: Session, transaction_id: int) -> Optional[Transaction]:
    return db.query(Transaction).filter(Transaction.id == transaction_id).first()

def get_transaction_by_number(db: Session, numero_transaction: str) -> Optional[Transaction]:
    return db.query(Transaction).filter(Transaction.numero_transaction == numero_transaction).first()

def create_transaction(db: Session, transaction: TransactionCreate, agent_id: int) -> Transaction:
    # Obtenir le taux de change actuel
    taux_change = get_taux_change_actuel(
        db, transaction.devise_source, transaction.devise_destination
    )
    
    if not taux_change:
        raise ValueError(f"Aucun taux de change disponible pour {transaction.devise_source} -> {transaction.devise_destination}")
    
    # Obtenir le service pour calculer la commission
    service = get_service(db, transaction.service_id)
    if not service:
        raise ValueError("Service non trouvé")
    
    commission = transaction.montant_envoye * (service.commission_rate / 100)
    montant_recu = calculate_received_amount(
        transaction.montant_envoye, 
        taux_change.taux, 
        commission
    )
    
    db_transaction = Transaction(
        numero_transaction=generate_transaction_number(),
        client_id=transaction.client_id,
        nom_beneficiaire=transaction.nom_beneficiaire,
        prenom_beneficiaire=transaction.prenom_beneficiaire,
        telephone_beneficiaire=transaction.telephone_beneficiaire,
        pays_destination=transaction.pays_destination,
        montant_envoye=transaction.montant_envoye,
        devise_source=transaction.devise_source,
        montant_recu=montant_recu,
        devise_destination=transaction.devise_destination,
        commission=commission,
        service_id=transaction.service_id,
        agent_id=agent_id,
        taux_change_id=taux_change.id,
        notes=transaction.notes
    )
    
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    
    # Créer un log de la transaction
    create_transaction_log(
        db, 
        TransactionLogCreate(
            transaction_id=db_transaction.id,
            user_id=agent_id,
            action="CREATED",
            nouveau_statut="en_attente",
            details="Transaction créée"
        )
    )
    
    return db_transaction

def update_transaction(
    db: Session, 
    transaction_id: int, 
    transaction_update: TransactionUpdate,
    user_id: int
) -> Optional[Transaction]:
    db_transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if db_transaction:
        ancien_statut = db_transaction.statut
        update_data = transaction_update.dict(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(db_transaction, field, value)
        
        # Mettre à jour les timestamps selon le statut
        if transaction_update.statut:
            if transaction_update.statut.value == "validee":
                db_transaction.date_validation = datetime.utcnow()
            elif transaction_update.statut.value == "annulee":
                db_transaction.date_annulation = datetime.utcnow()
        
        db.commit()
        db.refresh(db_transaction)
        
        # Créer un log de la modification
        create_transaction_log(
            db,
            TransactionLogCreate(
                transaction_id=transaction_id,
                user_id=user_id,
                action="UPDATED",
                ancien_statut=ancien_statut,
                nouveau_statut=db_transaction.statut,
                details=f"Transaction mise à jour: {transaction_update.dict(exclude_unset=True)}"
            )
        )
    
    return db_transaction

# Transaction Log CRUD
def create_transaction_log(db: Session, log: TransactionLogCreate) -> TransactionLog:
    db_log = TransactionLog(**log.dict())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

def get_transaction_logs(db: Session, transaction_id: int) -> List[TransactionLog]:
    return db.query(TransactionLog).filter(
        TransactionLog.transaction_id == transaction_id
    ).order_by(TransactionLog.timestamp.desc()).all()

# Alerte CRUD
def create_alerte(db: Session, alerte: AlerteActiviteCreate) -> AlerteActivite:
    db_alerte = AlerteActivite(**alerte.dict())
    db.add(db_alerte)
    db.commit()
    db.refresh(db_alerte)
    return db_alerte

def get_alertes_non_resolues(db: Session, skip: int = 0, limit: int = 100) -> List[AlerteActivite]:
    return db.query(AlerteActivite).filter(
        AlerteActivite.is_resolved == False
    ).order_by(AlerteActivite.created_at.desc()).offset(skip).limit(limit).all()

# Statistiques
def get_transaction_statistics(db: Session, date_debut: datetime = None, date_fin: datetime = None) -> dict:
    query = db.query(Transaction)
    
    if date_debut:
        query = query.filter(Transaction.created_at >= date_debut)
    if date_fin:
        query = query.filter(Transaction.created_at <= date_fin)
    
    transactions = query.all()
    
    total_transactions = len(transactions)
    total_montant_envoye = sum(t.montant_envoye for t in transactions)
    total_montant_recu = sum(t.montant_recu for t in transactions)
    total_commission = sum(t.commission for t in transactions)
    
    # Grouper par statut
    transactions_par_statut = {}
    for transaction in transactions:
        statut = transaction.statut.value
        transactions_par_statut[statut] = transactions_par_statut.get(statut, 0) + 1
    
    # Grouper par service
    transactions_par_service = {}
    for transaction in transactions:
        service = transaction.service.nom.value
        transactions_par_service[service] = transactions_par_service.get(service, 0) + 1
    
    # Grouper par pays
    transactions_par_pays = {}
    for transaction in transactions:
        pays = transaction.pays_destination
        transactions_par_pays[pays] = transactions_par_pays.get(pays, 0) + 1
    
    # Grouper par devise
    transactions_par_devise = {}
    for transaction in transactions:
        devise = f"{transaction.devise_source} -> {transaction.devise_destination}"
        transactions_par_devise[devise] = transactions_par_devise.get(devise, 0) + 1
    
    return {
        "total_transactions": total_transactions,
        "total_montant_envoye": total_montant_envoye,
        "total_montant_recu": total_montant_recu,
        "total_commission": total_commission,
        "transactions_par_statut": transactions_par_statut,
        "transactions_par_service": transactions_par_service,
        "transactions_par_pays": transactions_par_pays,
        "transactions_par_devise": transactions_par_devise
    }
