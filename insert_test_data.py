"""
Script simple pour insérer des données de test dans MongoDB
"""
from pymongo import MongoClient
from datetime import datetime, timedelta

def insert_test_data():
    """Insérer des données de test directement dans MongoDB"""
    try:
        # Connexion à MongoDB
        client = MongoClient("mongodb://localhost:27017/")
        db = client["rcw_transactions"]
        
        print("🚀 Connexion à MongoDB réussie")
        print(f"📊 Base de données: {db.name}")
        
        # 1. Insérer 5 utilisateurs
        print("\n📋 Insertion des utilisateurs...")
        users_collection = db["users"]
        
        users_data = [
            {
                "nom": "Dupont", 
                "prenom": "Jean", 
                "email": "jean.dupont@email.com", 
                "telephone": "+1-514-123-4567", 
                "role": "AGENT", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Martin", 
                "prenom": "Sophie", 
                "email": "sophie.martin@email.com", 
                "telephone": "+1-514-234-5678", 
                "role": "SUPERVISOR", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Tremblay", 
                "prenom": "Pierre", 
                "email": "pierre.tremblay@email.com", 
                "telephone": "+1-514-345-6789", 
                "role": "AGENT", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Gagnon", 
                "prenom": "Marie", 
                "email": "marie.gagnon@email.com", 
                "telephone": "+1-514-456-7890", 
                "role": "CLIENT", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Roy", 
                "prenom": "Luc", 
                "email": "luc.roy@email.com", 
                "telephone": "+1-514-567-8901", 
                "role": "CLIENT", 
                "is_active": True,
                "created_at": datetime.utcnow()
            }
        ]
        
        # Supprimer les utilisateurs existants et insérer les nouveaux
        users_collection.delete_many({})
        result = users_collection.insert_many(users_data)
        print(f"✅ {len(result.inserted_ids)} utilisateurs insérés")
        
        # 2. Insérer 5 services
        print("\n🛠️ Insertion des services...")
        services_collection = db["services"]
        
        services_data = [
            {
                "nom": "RIA Money Transfer", 
                "description": "Service de transfert RIA avec commission réduite", 
                "commission_rate": 2.5, 
                "service_type": "RIA", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Western Union Express", 
                "description": "Transfert rapide Western Union", 
                "commission_rate": 3.0, 
                "service_type": "WESTERN_UNION", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "MoneyGram Standard", 
                "description": "Service MoneyGram standard", 
                "commission_rate": 2.8, 
                "service_type": "MONEYGRAM", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "RIA Premium", 
                "description": "Service RIA premium avec taux préférentiel", 
                "commission_rate": 2.0, 
                "service_type": "RIA", 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "nom": "Western Union Economy", 
                "description": "Service Western Union économique", 
                "commission_rate": 3.5, 
                "service_type": "WESTERN_UNION", 
                "is_active": False,
                "created_at": datetime.utcnow()
            }
        ]
        
        services_collection.delete_many({})
        result = services_collection.insert_many(services_data)
        print(f"✅ {len(result.inserted_ids)} services insérés")
        
        # 3. Insérer 5 taux de change
        print("\n💱 Insertion des taux de change...")
        taux_collection = db["taux_change"]
        
        taux_data = [
            {
                "devise_source": "CAD", 
                "devise_destination": "EUR", 
                "taux": 0.68, 
                "date_effective": datetime.utcnow(), 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "devise_source": "CAD", 
                "devise_destination": "USD", 
                "taux": 0.73, 
                "date_effective": datetime.utcnow(), 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "devise_source": "USD", 
                "devise_destination": "EUR", 
                "taux": 0.93, 
                "date_effective": datetime.utcnow(), 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "devise_source": "EUR", 
                "devise_destination": "CAD", 
                "taux": 1.47, 
                "date_effective": datetime.utcnow(), 
                "is_active": True,
                "created_at": datetime.utcnow()
            },
            {
                "devise_source": "CAD", 
                "devise_destination": "XOF", 
                "taux": 410.50, 
                "date_effective": datetime.utcnow() - timedelta(days=1), 
                "is_active": False,
                "created_at": datetime.utcnow()
            }
        ]
        
        taux_collection.delete_many({})
        result = taux_collection.insert_many(taux_data)
        print(f"✅ {len(result.inserted_ids)} taux de change insérés")
        
        # Vérifier les données insérées
        print("\n📊 Vérification des données:")
        print(f"   - Utilisateurs: {users_collection.count_documents({})}")
        print(f"   - Services: {services_collection.count_documents({})}")
        print(f"   - Taux de change: {taux_collection.count_documents({})}")
        
        print(f"\n🎉 Données de test créées avec succès dans la base '{db.name}'!")
        print("🔄 Actualisez MongoDB Compass pour voir les nouvelles données")
        
        client.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    insert_test_data()
