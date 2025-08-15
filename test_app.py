"""
Script de test simple pour vérifier que l'application FastAPI fonctionne
"""

try:
    from fastapi import FastAPI
    print("✅ FastAPI importé avec succès")
except ImportError as e:
    print(f"❌ Erreur d'importation FastAPI: {e}")
    exit(1)

try:
    from app.database import Base, engine
    print("✅ Module database importé avec succès")
except ImportError as e:
    print(f"❌ Erreur d'importation database: {e}")

try:
    from app.models import User, Transaction, Service
    print("✅ Modèles importés avec succès")
except ImportError as e:
    print(f"❌ Erreur d'importation models: {e}")

try:
    from app.routers import auth, users, transactions, services
    print("✅ Routers importés avec succès")
except ImportError as e:
    print(f"❌ Erreur d'importation routers: {e}")

try:
    from main import app
    print("✅ Application principale importée avec succès")
    print("🎉 L'application est prête à être lancée!")
except ImportError as e:
    print(f"❌ Erreur d'importation main: {e}")

print("\n📋 Pour lancer l'application:")
print("1. Installez les dépendances: pip install -r requirements.txt")
print("2. Configurez PostgreSQL ou utilisez SQLite pour les tests")
print("3. Lancez: uvicorn main:app --reload")
