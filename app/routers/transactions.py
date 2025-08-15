from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.schemas import (
    Transaction, TransactionCreate, TransactionUpdate, TransactionFilter,
    TransactionLog, StatistiquesTransactions
)
from app.auth import get_current_active_user, require_role
from app.crud import (
    get_transactions, get_transaction, create_transaction, update_transaction,
    get_transaction_by_number, get_transaction_logs, get_transaction_statistics
)
from app.models import UserRole, User

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.get("/", response_model=List[Transaction])
async def read_transactions(
    skip: int = 0,
    limit: int = 100,
    client_id: Optional[int] = Query(None),
    agent_id: Optional[int] = Query(None),
    service_id: Optional[int] = Query(None),
    statut: Optional[str] = Query(None),
    pays_destination: Optional[str] = Query(None),
    devise_source: Optional[str] = Query(None),
    devise_destination: Optional[str] = Query(None),
    date_debut: Optional[datetime] = Query(None),
    date_fin: Optional[datetime] = Query(None),
    montant_min: Optional[float] = Query(None),
    montant_max: Optional[float] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Lister les transactions avec filtres optionnels"""
    filters = TransactionFilter(
        client_id=client_id,
        agent_id=agent_id,
        service_id=service_id,
        statut=statut,
        pays_destination=pays_destination,
        devise_source=devise_source,
        devise_destination=devise_destination,
        date_debut=date_debut,
        date_fin=date_fin,
        montant_min=montant_min,
        montant_max=montant_max
    )
    
    # Les clients ne peuvent voir que leurs propres transactions
    if current_user.role == UserRole.CLIENT:
        filters.client_id = current_user.id
    
    transactions = get_transactions(db, filters=filters, skip=skip, limit=limit)
    return transactions

@router.get("/{transaction_id}", response_model=Transaction)
async def read_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtenir une transaction par ID"""
    db_transaction = get_transaction(db, transaction_id=transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction non trouvée")
    
    # Vérifier les permissions
    if (current_user.role == UserRole.CLIENT and 
        db_transaction.client_id != current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès non autorisé"
        )
    
    return db_transaction

@router.get("/numero/{numero_transaction}", response_model=Transaction)
async def read_transaction_by_number(
    numero_transaction: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtenir une transaction par numéro"""
    db_transaction = get_transaction_by_number(db, numero_transaction=numero_transaction)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction non trouvée")
    
    # Vérifier les permissions
    if (current_user.role == UserRole.CLIENT and 
        db_transaction.client_id != current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès non autorisé"
        )
    
    return db_transaction

@router.post("/", response_model=Transaction)
async def create_new_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.AGENT, UserRole.SUPERVISOR]))
):
    """Créer une nouvelle transaction (agents et superviseurs uniquement)"""
    try:
        return create_transaction(db=db, transaction=transaction, agent_id=current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{transaction_id}", response_model=Transaction)
async def update_existing_transaction(
    transaction_id: int,
    transaction_update: TransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.AGENT, UserRole.SUPERVISOR]))
):
    """Mettre à jour une transaction (agents et superviseurs uniquement)"""
    db_transaction = get_transaction(db, transaction_id=transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction non trouvée")
    
    # Les agents ne peuvent modifier que leurs propres transactions
    if (current_user.role == UserRole.AGENT and 
        db_transaction.agent_id != current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous ne pouvez modifier que vos propres transactions"
        )
    
    updated_transaction = update_transaction(
        db, transaction_id=transaction_id, 
        transaction_update=transaction_update, 
        user_id=current_user.id
    )
    return updated_transaction

@router.get("/{transaction_id}/logs", response_model=List[TransactionLog])
async def read_transaction_logs(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.AGENT, UserRole.SUPERVISOR]))
):
    """Obtenir l'historique des modifications d'une transaction"""
    db_transaction = get_transaction(db, transaction_id=transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction non trouvée")
    
    logs = get_transaction_logs(db, transaction_id=transaction_id)
    return logs

@router.get("/stats/dashboard", response_model=StatistiquesTransactions)
async def get_dashboard_statistics(
    date_debut: Optional[datetime] = Query(None),
    date_fin: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.SUPERVISOR]))
):
    """Obtenir les statistiques pour le tableau de bord (superviseurs uniquement)"""
    stats = get_transaction_statistics(db, date_debut=date_debut, date_fin=date_fin)
    return StatistiquesTransactions(**stats)
