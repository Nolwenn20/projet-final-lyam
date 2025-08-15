import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

load_dotenv()

MONGODB_URL = os.getenv("DATABASE_URL", "mongodb://localhost:27017/rcw_transactions")
MONGODB_DB = os.getenv("MONGODB_DB", "rcw_transactions")

# Les modèles Beanie seront importés dynamiquement dans main.py lors de l'initialisation

async def init_db():
    client = AsyncIOMotorClient(MONGODB_URL)
    db = client[MONGODB_DB]
    # Les modèles seront passés lors de l'appel à init_beanie dans main.py
    return db


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
