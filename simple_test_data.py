"""
Script simple pour créer des données de test directement via MongoDB
"""
import asyncio
import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import init_db
from beanie import init_beanie
from app.models import User, Service, TauxChange, UserRole, ServiceType
from datetime import datetime, timedelta

async def create_simple_test_data():
    """Créer des données de test simples"""
    try:
        # Initialiser la base de données
        database = await init_db()
        await init_beanie(database=database, document_models=[User, Service, TauxChange])
        
        print("🚀 Création des données de test...")
        
        # 1. Créer 5 utilisateurs
        print("📋 Création des utilisateurs...")
        users_data = [
            {"nom": "Dupont", "prenom": "Jean", "email": "jean.dupont@email.com", "telephone": "+1-514-123-4567", "role": UserRole.AGENT, "is_active": True},
            {"nom": "Martin", "prenom": "Sophie", "email": "sophie.martin@email.com", "telephone": "+1-514-234-5678", "role": UserRole.SUPERVISOR, "is_active": True},
            {"nom": "Tremblay", "prenom": "Pierre", "email": "pierre.tremblay@email.com", "telephone": "+1-514-345-6789", "role": UserRole.AGENT, "is_active": True},
            {"nom": "Gagnon", "prenom": "Marie", "email": "marie.gagnon@email.com", "telephone": "+1-514-456-7890", "role": UserRole.CLIENT, "is_active": True},
            {"nom": "Roy", "prenom": "Luc", "email": "luc.roy@email.com", "telephone": "+1-514-567-8901", "role": UserRole.CLIENT, "is_active": True}
        ]
        
        for user_data in users_data:
            user = User(**user_data)
            await user.insert()
            print(f"✅ Utilisateur créé: {user.prenom} {user.nom}")
        
        # 2. Créer 5 services
        print("🛠️ Création des services...")
        services_data = [
            {"nom": "RIA Money Transfer", "description": "Service de transfert RIA avec commission réduite", "commission_rate": 2.5, "service_type": ServiceType.RIA, "is_active": True},
            {"nom": "Western Union Express", "description": "Transfert rapide Western Union", "commission_rate": 3.0, "service_type": ServiceType.WESTERN_UNION, "is_active": True},
            {"nom": "MoneyGram Standard", "description": "Service MoneyGram standard", "commission_rate": 2.8, "service_type": ServiceType.MONEYGRAM, "is_active": True},
            {"nom": "RIA Premium", "description": "Service RIA premium avec taux préférentiel", "commission_rate": 2.0, "service_type": ServiceType.RIA, "is_active": True},
            {"nom": "Western Union Economy", "description": "Service Western Union économique", "commission_rate": 3.5, "service_type": ServiceType.WESTERN_UNION, "is_active": False}
        ]
        
        for service_data in services_data:
            service = Service(**service_data)
            await service.insert()
            print(f"✅ Service créé: {service.nom}")
        
        # 3. Créer 5 taux de change
        print("💱 Création des taux de change...")
        taux_data = [
            {"devise_source": "CAD", "devise_destination": "EUR", "taux": 0.68, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "USD", "taux": 0.73, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "USD", "devise_destination": "EUR", "taux": 0.93, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "EUR", "devise_destination": "CAD", "taux": 1.47, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "XOF", "taux": 410.50, "date_effective": datetime.utcnow() - timedelta(days=1), "is_active": False}
        ]
        
        for taux_data_item in taux_data:
            taux = TauxChange(**taux_data_item)
            await taux.insert()
            print(f"✅ Taux créé: {taux.devise_source}/{taux.devise_destination} = {taux.taux}")
        
        print("\n🎉 Données de test créées avec succès!")
        print("📊 Résumé:")
        print(f"   - 5 utilisateurs")
        print(f"   - 5 services")
        print(f"   - 5 taux de change")
        print(f"\n🌐 Teste maintenant ton frontend sur http://localhost:3000")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    asyncio.run(create_simple_test_data())
