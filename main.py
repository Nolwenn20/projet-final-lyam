"""
API de Gestion de Transactions Numériques (RCW-E25)
Auteur: Lionnel Yemele – Institut Teccart

API centralisée pour les opérations de transfert d'argent via RIA, Western Union, MoneyGram
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uvicorn
import logging
from datetime import datetime

# Imports des modules de l'application
from app.database import init_db
from beanie import init_beanie
from app.models import User, Service, TauxChange, Transaction, TransactionLog, AlerteActivite
from app.routers import auth, users, transactions, services, taux, test_data
from app.models import UserRole, TransactionStatus, ServiceType

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestionnaire du cycle de vie de l'application"""
    # Startup
    logger.info("🚀 Démarrage de l'API de Gestion de Transactions (MongoDB)")
    try:
        db = await init_db()
        await init_beanie(
            database=db,
            document_models=[User, Service, TauxChange, Transaction, TransactionLog, AlerteActivite]
        )
        logger.info("✅ Initialisation Beanie/MongoDB réussie")
    except Exception as e:
        logger.error(f"❌ Erreur lors de l'initialisation MongoDB: {e}")
        raise
    yield
    # Shutdown
    logger.info("🛑 Arrêt de l'API de Gestion de Transactions")

# Création de l'instance FastAPI
app = FastAPI(
    title="API de Gestion de Transactions Numériques",
    description="""
    ## API centralisée pour la gestion des transactions de transfert d'argent
    
    Cette API permet de gérer les opérations de transfert d'argent via différents services:
    - **RIA Money Transfer**
    - **Western Union**
    - **MoneyGram**
    
    ### Fonctionnalités principales:
    - 👥 Gestion des utilisateurs (agents, superviseurs, clients)
    - 💰 Enregistrement et suivi des transactions
    - 🔍 Recherche multi-critères
    - 📊 Tableau de bord de supervision
    - 🔐 Authentification JWT
    - 📝 Logs et historique complet
    
    ### Auteur: Lionnel Yemele – Institut Teccart
    """,
    version="1.0.0",
    contact={
        "name": "Lionnel Yemele",
        "email": "raoul.elouga@teccart.qc.ca",
        "url": "https://www.teccart.qc.ca",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    lifespan=lifespan
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifier les domaines autorisés
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware pour logging des requêtes
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = datetime.now()
    
    # Log de la requête entrante
    logger.info(f"📥 {request.method} {request.url.path} - IP: {request.client.host}")
    
    response = await call_next(request)
    
    # Calcul du temps de traitement
    process_time = (datetime.now() - start_time).total_seconds()
    
    # Log de la réponse
    logger.info(f"📤 {request.method} {request.url.path} - Status: {response.status_code} - Time: {process_time:.3f}s")
    
    return response

# Gestionnaire d'erreurs global
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"❌ Erreur non gérée: {str(exc)} - URL: {request.url.path}")
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Une erreur interne s'est produite",
            "timestamp": datetime.now().isoformat(),
            "path": request.url.path
        }
    )

# Gestionnaire d'erreurs HTTP
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.warning(f"⚠️ Erreur HTTP {exc.status_code}: {exc.detail} - URL: {request.url.path}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "timestamp": datetime.now().isoformat(),
            "path": request.url.path
        }
    )

# Route racine avec informations sur l'API
@app.get("/", tags=["Informations"])
async def root():
    """Point d'entrée principal de l'API"""
    return {
        "message": "🏦 API de Gestion de Transactions Numériques",
        "version": "1.0.0",
        "author": "Lionnel Yemele – Institut Teccart",
        "description": "API centralisée pour les opérations de transfert d'argent",
        "services_supportes": ["RIA", "Western Union", "MoneyGram"],
        "documentation": "/docs",
        "redoc": "/redoc",
        "timestamp": datetime.now().isoformat(),
        "status": "🟢 Opérationnel"
    }

# Route de santé de l'API
@app.get("/health", tags=["Monitoring"])
async def health_check():
    """Vérification de l'état de santé de l'API"""
    try:
        db = await init_db()
        # Test simple sur la connexion MongoDB (list collections)
        collections = await db.list_collection_names()
        db_status = f"🟢 Connectée ({len(collections)} collections)"
    except Exception as e:
        logger.error(f"❌ Erreur de connexion MongoDB: {e}")
        db_status = "🔴 Erreur"
    return {
        "status": "🟢 Healthy",
        "timestamp": datetime.now().isoformat(),
        "database": db_status,
        "version": "1.0.0",
        "uptime": "En cours..."
    }

# Route d'informations sur les enums
@app.get("/enums", tags=["Informations"])
async def get_enums():
    """Récupérer les énumérations utilisées dans l'API"""
    return {
        "user_roles": [role.value for role in UserRole],
        "transaction_statuses": [status.value for status in TransactionStatus],
        "service_types": [service.value for service in ServiceType]
    }

# Inclusion des routers
app.include_router(auth.router)
app.include_router(users.router, prefix="/api/v1")
app.include_router(transactions.router, prefix="/api/v1")
app.include_router(services.router, prefix="/api/v1")
app.include_router(taux.router, prefix="/api/v1")
app.include_router(test_data.router, prefix="/api/v1")

# Point d'entrée principal pour l'exécution
if __name__ == "__main__":
    logger.info("🚀 Lancement du serveur de développement")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
        access_log=True
    )
