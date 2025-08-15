"""
Script pour créer des données de test pour la démonstration
5 enregistrements par modèle principal
"""
import asyncio
from datetime import datetime, timedelta
from app.database import init_db
from beanie import init_beanie
from app.models import User, Service, TauxChange, Transaction, TransactionLog, AlerteActivite
from app.models import UserRole, TransactionStatus, ServiceType

async def create_test_data():
    """Créer des données de test pour la démonstration"""
    
    # Utiliser la configuration existante
    database = await init_db()
    
    # Initialisation Beanie
    await init_beanie(
        database=database,
        document_models=[User, Service, TauxChange, Transaction, TransactionLog, AlerteActivite]
    )
    
    print("🚀 Création des données de test...")
    
    # 1. Créer 5 utilisateurs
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
        print(f"✅ Utilisateur créé: {user.prenom} {user.nom} ({user.role})")
    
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
        print(f"✅ Service créé: {service.nom} ({service.commission_rate}%)")
    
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
        print(f"✅ Taux créé: {taux.devise_source}/{taux.devise_destination} = {taux.taux}")
    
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
        print(f"✅ Transaction créée: {transaction.numero_transaction} - {transaction.statut} ({transaction.montant_envoye} {transaction.devise_source})")
    
    print(f"\n🎉 Données de test créées avec succès!")
    print(f"📊 Résumé:")
    print(f"   - {len(users)} utilisateurs")
    print(f"   - {len(services)} services")
    print(f"   - {len(taux_list)} taux de change")
    print(f"   - {len(transactions)} transactions")
    print(f"\n🌐 Teste maintenant ton frontend sur http://localhost:3000")

if __name__ == "__main__":
    asyncio.run(create_test_data())
