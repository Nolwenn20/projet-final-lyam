#!/usr/bin/env python3
"""
Script pour démarrer le serveur FastAPI avec gestion des erreurs
"""
import sys
import os

# Ajouter le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import uvicorn
    from main import app
    
    print("🚀 Démarrage du serveur FastAPI...")
    print("📡 Backend API disponible sur: http://localhost:8000")
    print("📋 Documentation API: http://localhost:8000/docs")
    print("🌐 Frontend disponible sur: http://localhost:3000")
    print("\n" + "="*50)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
    
except ImportError as e:
    print(f"❌ Erreur d'import: {e}")
    print("💡 Installez les dépendances avec: pip install fastapi uvicorn motor beanie python-dotenv")
    sys.exit(1)
except Exception as e:
    print(f"❌ Erreur lors du démarrage: {e}")
    sys.exit(1)
