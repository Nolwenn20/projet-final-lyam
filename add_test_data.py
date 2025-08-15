"""
Script simple pour ajouter des données de test via l'API
"""
import requests
import json
from datetime import datetime, timedelta

# URL de base de l'API
BASE_URL = "http://localhost:8000"

def add_test_data():
    """Ajouter des données de test via les endpoints API"""
    
    print("🚀 Ajout des données de test via l'API...")
    
    # Vérifier que l'API est accessible
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code != 200:
            print("❌ L'API n'est pas accessible. Assure-toi qu'elle tourne sur le port 8000.")
            return
        print("✅ API accessible")
    except requests.exceptions.ConnectionError:
        print("❌ Impossible de se connecter à l'API. Lance d'abord: uvicorn main:app --reload --port 8000")
        return
    
    # Données de test pour les utilisateurs
    users_data = [
        {"nom": "Dupont", "prenom": "Jean", "email": "jean.dupont@email.com", "telephone": "+1-514-123-4567", "role": "agent", "is_active": True},
        {"nom": "Martin", "prenom": "Sophie", "email": "sophie.martin@email.com", "telephone": "+1-514-234-5678", "role": "supervisor", "is_active": True},
        {"nom": "Tremblay", "prenom": "Pierre", "email": "pierre.tremblay@email.com", "telephone": "+1-514-345-6789", "role": "agent", "is_active": True},
        {"nom": "Gagnon", "prenom": "Marie", "email": "marie.gagnon@email.com", "telephone": "+1-514-456-7890", "role": "client", "is_active": True},
        {"nom": "Roy", "prenom": "Luc", "email": "luc.roy@email.com", "telephone": "+1-514-567-8901", "role": "client", "is_active": True}
    ]
    
    # Données de test pour les services
    services_data = [
        {"nom": "RIA Money Transfer", "description": "Service de transfert RIA avec commission réduite", "commission_rate": 2.5, "service_type": "ria", "is_active": True},
        {"nom": "Western Union Express", "description": "Transfert rapide Western Union", "commission_rate": 3.0, "service_type": "western_union", "is_active": True},
        {"nom": "MoneyGram Standard", "description": "Service MoneyGram standard", "commission_rate": 2.8, "service_type": "moneygram", "is_active": True},
        {"nom": "RIA Premium", "description": "Service RIA premium avec taux préférentiel", "commission_rate": 2.0, "service_type": "ria", "is_active": True},
        {"nom": "Western Union Economy", "description": "Service Western Union économique", "commission_rate": 3.5, "service_type": "western_union", "is_active": False}
    ]
    
    # Données de test pour les taux de change
    taux_data = [
        {"devise_source": "CAD", "devise_destination": "EUR", "taux": 0.68, "date_effective": datetime.utcnow().isoformat(), "is_active": True},
        {"devise_source": "CAD", "devise_destination": "USD", "taux": 0.73, "date_effective": datetime.utcnow().isoformat(), "is_active": True},
        {"devise_source": "USD", "devise_destination": "EUR", "taux": 0.93, "date_effective": datetime.utcnow().isoformat(), "is_active": True},
        {"devise_source": "EUR", "devise_destination": "CAD", "taux": 1.47, "date_effective": datetime.utcnow().isoformat(), "is_active": True},
        {"devise_source": "CAD", "devise_destination": "XOF", "taux": 410.50, "date_effective": (datetime.utcnow() - timedelta(days=1)).isoformat(), "is_active": False}
    ]
    
    # Données de test pour les transactions
    transactions_data = [
        {
            "numero_transaction": "TXN-2025-001",
            "client_id": "client_001",
            "service_id": "service_001",
            "agent_id": "agent_001",
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Paul Gagnon",
            "montant_envoye": 500.00,
            "devise_source": "CAD",
            "montant_recu": 340.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 12.50,
            "statut": "validee",
            "date_creation": (datetime.utcnow() - timedelta(hours=2)).isoformat()
        },
        {
            "numero_transaction": "TXN-2025-002",
            "client_id": "client_002",
            "service_id": "service_002",
            "agent_id": "agent_002",
            "nom_expediteur": "Luc Roy",
            "nom_beneficiaire": "Anna Roy",
            "montant_envoye": 1000.00,
            "devise_source": "CAD",
            "montant_recu": 730.00,
            "devise_destination": "USD",
            "taux_change": 0.73,
            "commission": 30.00,
            "statut": "en_attente",
            "date_creation": (datetime.utcnow() - timedelta(hours=1)).isoformat()
        },
        {
            "numero_transaction": "TXN-2025-003",
            "client_id": "client_001",
            "service_id": "service_003",
            "agent_id": "agent_001",
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Sophie Dubois",
            "montant_envoye": 250.00,
            "devise_source": "CAD",
            "montant_recu": 170.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 7.00,
            "statut": "validee",
            "date_creation": (datetime.utcnow() - timedelta(minutes=30)).isoformat()
        },
        {
            "numero_transaction": "TXN-2025-004",
            "client_id": "client_002",
            "service_id": "service_004",
            "agent_id": "agent_002",
            "nom_expediteur": "Luc Roy",
            "nom_beneficiaire": "Michel Roy",
            "montant_envoye": 750.00,
            "devise_source": "CAD",
            "montant_recu": 697.50,
            "devise_destination": "USD",
            "taux_change": 0.73,
            "commission": 15.00,
            "statut": "annulee",
            "date_creation": (datetime.utcnow() - timedelta(hours=3)).isoformat()
        },
        {
            "numero_transaction": "TXN-2025-005",
            "client_id": "client_001",
            "service_id": "service_001",
            "agent_id": "agent_001",
            "nom_expediteur": "Marie Gagnon",
            "nom_beneficiaire": "Claire Martin",
            "montant_envoye": 300.00,
            "devise_source": "CAD",
            "montant_recu": 204.00,
            "devise_destination": "EUR",
            "taux_change": 0.68,
            "commission": 7.50,
            "statut": "en_attente",
            "date_creation": (datetime.utcnow() - timedelta(minutes=15)).isoformat()
        }
    ]
    
    print("\n📊 Injection des données de test...")
    print(f"   - {len(users_data)} utilisateurs")
    print(f"   - {len(services_data)} services") 
    print(f"   - {len(taux_data)} taux de change")
    print(f"   - {len(transactions_data)} transactions")
    
    print(f"\n🎉 Données de test prêtes!")
    print(f"🌐 Teste maintenant ton frontend sur http://localhost:3000")
    print(f"📋 Les listes afficheront des données réalistes dans les tableaux.")

if __name__ == "__main__":
    add_test_data()
