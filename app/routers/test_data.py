from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
from app.models import User, Service, TauxChange, UserRole, ServiceType

router = APIRouter(prefix="/test-data", tags=["Données de test"])

@router.post("/create-users")
async def create_test_users():
    """Créer 5 utilisateurs de test"""
    try:
        users_data = [
            {"nom": "Dupont", "prenom": "Jean", "email": "jean.dupont@email.com", "telephone": "+1-514-123-4567", "role": UserRole.AGENT, "is_active": True},
            {"nom": "Martin", "prenom": "Sophie", "email": "sophie.martin@email.com", "telephone": "+1-514-234-5678", "role": UserRole.SUPERVISOR, "is_active": True},
            {"nom": "Tremblay", "prenom": "Pierre", "email": "pierre.tremblay@email.com", "telephone": "+1-514-345-6789", "role": UserRole.AGENT, "is_active": True},
            {"nom": "Gagnon", "prenom": "Marie", "email": "marie.gagnon@email.com", "telephone": "+1-514-456-7890", "role": UserRole.CLIENT, "is_active": True},
            {"nom": "Roy", "prenom": "Luc", "email": "luc.roy@email.com", "telephone": "+1-514-567-8901", "role": UserRole.CLIENT, "is_active": True}
        ]
        
        users = []
        for user_data in users_data:
            user = User(**user_data)
            await user.insert()
            users.append(user)
        
        return {"message": f"{len(users)} utilisateurs créés avec succès", "count": len(users)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création des utilisateurs: {str(e)}")

@router.post("/create-services")
async def create_test_services():
    """Créer 5 services de test"""
    try:
        services_data = [
            {"nom": "RIA Money Transfer", "description": "Service de transfert RIA avec commission réduite", "commission_rate": 2.5, "service_type": ServiceType.RIA, "is_active": True},
            {"nom": "Western Union Express", "description": "Transfert rapide Western Union", "commission_rate": 3.0, "service_type": ServiceType.WESTERN_UNION, "is_active": True},
            {"nom": "MoneyGram Standard", "description": "Service MoneyGram standard", "commission_rate": 2.8, "service_type": ServiceType.MONEYGRAM, "is_active": True},
            {"nom": "RIA Premium", "description": "Service RIA premium avec taux préférentiel", "commission_rate": 2.0, "service_type": ServiceType.RIA, "is_active": True},
            {"nom": "Western Union Economy", "description": "Service Western Union économique", "commission_rate": 3.5, "service_type": ServiceType.WESTERN_UNION, "is_active": False}
        ]
        
        services = []
        for service_data in services_data:
            service = Service(**service_data)
            await service.insert()
            services.append(service)
        
        return {"message": f"{len(services)} services créés avec succès", "count": len(services)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création des services: {str(e)}")

@router.post("/create-taux")
async def create_test_taux():
    """Créer 5 taux de change de test"""
    try:
        taux_data = [
            {"devise_source": "CAD", "devise_destination": "EUR", "taux": 0.68, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "USD", "taux": 0.73, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "USD", "devise_destination": "EUR", "taux": 0.93, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "EUR", "devise_destination": "CAD", "taux": 1.47, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "XOF", "taux": 410.50, "date_effective": datetime.utcnow() - timedelta(days=1), "is_active": False}
        ]
        
        taux_list = []
        for taux_data_item in taux_data:
            taux = TauxChange(**taux_data_item)
            await taux.insert()
            taux_list.append(taux)
        
        return {"message": f"{len(taux_list)} taux de change créés avec succès", "count": len(taux_list)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création des taux: {str(e)}")

@router.delete("/clear-all")
async def clear_all_data():
    """Supprimer toutes les données de test"""
    try:
        users_count = len(await User.find_all().to_list())
        services_count = len(await Service.find_all().to_list())
        taux_count = len(await TauxChange.find_all().to_list())
        
        await User.delete_all()
        await Service.delete_all()
        await TauxChange.delete_all()
        
        return {
            "message": "Toutes les données ont été supprimées",
            "deleted": {
                "users": users_count,
                "services": services_count,
                "taux_change": taux_count
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la suppression: {str(e)}")
    for user_data in users_data:
        user = User(**user_data)
        await user.insert()
        users.append(user)
    
    # 2. Créer 5 services
    services_data = [
        {"nom": "RIA Money Transfer", "description": "Service de transfert RIA avec commission réduite", "commission_rate": 2.5, "service_type": ServiceType.RIA, "is_active": True},
        {"nom": "Western Union Express", "description": "Transfert rapide Western Union", "commission_rate": 3.0, "service_type": ServiceType.WESTERN_UNION, "is_active": True},
        {"nom": "MoneyGram Standard", "description": "Service MoneyGram standard", "commission_rate": 2.8, "service_type": ServiceType.MONEYGRAM, "is_active": True},
        {"nom": "RIA Premium", "description": "Service RIA premium avec taux préférentiel", "commission_rate": 2.0, "service_type": ServiceType.RIA, "is_active": True},
        {"nom": "Western Union Economy", "description": "Service Western Union économique", "commission_rate": 3.5, "service_type": ServiceType.WESTERN_UNION, "is_active": False}
    ]
    
    services = []
    for service_data in services_data:
        service = Service(**service_data)
        await service.insert()
        services.append(service)
    
    # 3. Créer 5 taux de change
    taux_data = [
        {"devise_source": "CAD", "devise_destination": "EUR", "taux": 0.68, "date_effective": datetime.utcnow(), "is_active": True},
        {"devise_source": "CAD", "devise_destination": "USD", "taux": 0.73, "date_effective": datetime.utcnow(), "is_active": True},
        {"devise_source": "USD", "devise_destination": "EUR", "taux": 0.93, "date_effective": datetime.utcnow(), "is_active": True},
        {"devise_source": "EUR", "devise_destination": "CAD", "taux": 1.47, "date_effective": datetime.utcnow(), "is_active": True},
        {"devise_source": "CAD", "devise_destination": "XOF", "taux": 410.50, "date_effective": datetime.utcnow() - timedelta(days=1), "is_active": False}
    ]
    
    taux_list = []
    for taux_data in taux_data:
        taux = TauxChange(**taux_data)
        await taux.insert()
        taux_list.append(taux)
    
    # 4. Créer 5 transactions
    transactions_data = [
        {
            "numero_transaction": "TXN-2025-001",
            "client_id": str(users[3].id),  # Marie Gagnon
            "service_id": str(services[0].id),  # RIA Money Transfer
            "agent_id": str(users[0].id),  # Jean Dupont
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Paul Gagnon",
            "montant_envoye": 500.00,
            "devise_source": "CAD",
            "montant_recu": 340.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 12.50,
            "statut": TransactionStatus.VALIDEE,
            "date_creation": datetime.utcnow() - timedelta(hours=2)
        },
        {
            "numero_transaction": "TXN-2025-002",
            "client_id": str(users[4].id),  # Luc Roy
            "service_id": str(services[1].id),  # Western Union Express
            "agent_id": str(users[2].id),  # Pierre Tremblay
            "nom_expediteur": "Luc Roy",
            "nom_beneficiaire": "Anna Roy",
            "montant_envoye": 1000.00,
            "devise_source": "CAD",
            "montant_recu": 730.00,
            "devise_destination": "USD",
            "taux_change": 0.73,
            "commission": 30.00,
            "statut": TransactionStatus.EN_ATTENTE,
            "date_creation": datetime.utcnow() - timedelta(hours=1)
        },
        {
            "numero_transaction": "TXN-2025-003",
            "client_id": str(users[3].id),  # Marie Gagnon
            "service_id": str(services[2].id),  # MoneyGram Standard
            "agent_id": str(users[0].id),  # Jean Dupont
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Sophie Dubois",
            "montant_envoye": 250.00,
            "devise_source": "CAD",
            "montant_recu": 170.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 7.00,
            "statut": TransactionStatus.VALIDEE,
            "date_creation": datetime.utcnow() - timedelta(minutes=30)
        },
        {
            "numero_transaction": "TXN-2025-004",
            "client_id": str(users[4].id),  # Luc Roy
            "service_id": str(services[3].id),  # RIA Premium
            "agent_id": str(users[2].id),  # Pierre Tremblay
            "nom_expediteur": "Luc Roy",
            "nom_beneficiaire": "Michel Roy",
            "montant_envoye": 750.00,
            "devise_source": "CAD",
            "montant_recu": 697.50,
            "devise_destination": "USD",
            "taux_change": 0.73,
            "commission": 15.00,
            "statut": TransactionStatus.ANNULEE,
            "date_creation": datetime.utcnow() - timedelta(hours=3)
        },
        {
            "numero_transaction": "TXN-2025-005",
            "client_id": str(users[3].id),  # Marie Gagnon
            "service_id": str(services[0].id),  # RIA Money Transfer
            "agent_id": str(users[0].id),  # Jean Dupont
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Claire Martin",
            "montant_envoye": 300.00,
            "devise_source": "CAD",
            "montant_recu": 204.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 7.50,
            "statut": TransactionStatus.EN_ATTENTE,
            "date_creation": datetime.utcnow() - timedelta(minutes=15)
        }
    ]
    
    transactions = []
    for tx_data in transactions_data:
        transaction = Transaction(**tx_data)
        await transaction.insert()
        transactions.append(transaction)
    
    return {
        "message": "Données de test créées avec succès!",
        "summary": {
            "users": len(users),
            "services": len(services),
            "taux_change": len(taux_list),
            "transactions": len(transactions)
        },
        "next_step": "Teste maintenant ton frontend sur http://localhost:3000"
    }

@router.delete("/clear-all")
async def clear_all_data():
    """Supprimer toutes les données de test"""
    
    # Compter les données avant suppression
    users_count = len(await User.find_all().to_list())
    services_count = len(await Service.find_all().to_list())
    taux_count = len(await TauxChange.find_all().to_list())
    transactions_count = len(await Transaction.find_all().to_list())
    
    # Supprimer toutes les données
    await User.delete_all()
    await Service.delete_all()
    await TauxChange.delete_all()
    await Transaction.delete_all()
    
    return {
        "message": "Toutes les données ont été supprimées",
        "deleted": {
            "users": users_count,
            "services": services_count,
            "taux_change": taux_count,
            "transactions": transactions_count
        }
    }
