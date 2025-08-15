"""
Script pour créer des données de test directement dans MongoDB
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timedelta

async def create_test_data():
    """Créer des données de test directement dans MongoDB"""
    try:
        # Connexion à MongoDB
        client = AsyncIOMotorClient("mongodb://localhost:27017")
        db = client.rcw_transactions
        
        print("🚀 Création des données de test...")
        
        # 1. Créer 5 utilisateurs
        print("📋 Création des utilisateurs...")
        users_collection = db.users
        
        users_data = [
            {"nom": "Dupont", "prenom": "Jean", "email": "jean.dupont@email.com", "telephone": "+1-514-123-4567", "role": "AGENT", "is_active": True},
            {"nom": "Martin", "prenom": "Sophie", "email": "sophie.martin@email.com", "telephone": "+1-514-234-5678", "role": "SUPERVISOR", "is_active": True},
            {"nom": "Tremblay", "prenom": "Pierre", "email": "pierre.tremblay@email.com", "telephone": "+1-514-345-6789", "role": "AGENT", "is_active": True},
            {"nom": "Gagnon", "prenom": "Marie", "email": "marie.gagnon@email.com", "telephone": "+1-514-456-7890", "role": "CLIENT", "is_active": True},
            {"nom": "Roy", "prenom": "Luc", "email": "luc.roy@email.com", "telephone": "+1-514-567-8901", "role": "CLIENT", "is_active": True}
        ]
        
        # Supprimer les utilisateurs existants et insérer les nouveaux
        await users_collection.delete_many({})
        result = await users_collection.insert_many(users_data)
        print(f"✅ {len(result.inserted_ids)} utilisateurs créés")
        
        # 2. Créer 5 services
        print("🛠️ Création des services...")
        services_collection = db.services
        
        services_data = [
            {"nom": "RIA Money Transfer", "description": "Service de transfert RIA avec commission réduite", "commission_rate": 2.5, "service_type": "RIA", "is_active": True},
            {"nom": "Western Union Express", "description": "Transfert rapide Western Union", "commission_rate": 3.0, "service_type": "WESTERN_UNION", "is_active": True},
            {"nom": "MoneyGram Standard", "description": "Service MoneyGram standard", "commission_rate": 2.8, "service_type": "MONEYGRAM", "is_active": True},
            {"nom": "RIA Premium", "description": "Service RIA premium avec taux préférentiel", "commission_rate": 2.0, "service_type": "RIA", "is_active": True},
            {"nom": "Western Union Economy", "description": "Service Western Union économique", "commission_rate": 3.5, "service_type": "WESTERN_UNION", "is_active": False}
        ]
        
        await services_collection.delete_many({})
        result = await services_collection.insert_many(services_data)
        print(f"✅ {len(result.inserted_ids)} services créés")
        
        # 3. Créer 5 taux de change
        print("💱 Création des taux de change...")
        taux_collection = db.taux_change
        
        taux_data = [
            {"devise_source": "CAD", "devise_destination": "EUR", "taux": 0.68, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "USD", "taux": 0.73, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "USD", "devise_destination": "EUR", "taux": 0.93, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "EUR", "devise_destination": "CAD", "taux": 1.47, "date_effective": datetime.utcnow(), "is_active": True},
            {"devise_source": "CAD", "devise_destination": "XOF", "taux": 410.50, "date_effective": datetime.utcnow() - timedelta(days=1), "is_active": False}
        ]
        
        await taux_collection.delete_many({})
        result = await taux_collection.insert_many(taux_data)
        print(f"✅ {len(result.inserted_ids)} taux de change créés")
        
        print("\n🎉 Données de test créées avec succès!")
        print("📊 Résumé:")
        print(f"   - 5 utilisateurs")
        print(f"   - 5 services") 
        print(f"   - 5 taux de change")
        
        client.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    asyncio.run(create_test_data())
