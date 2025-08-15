from beanie import Document
from pydantic import EmailStr, Field
from typing import Optional, List
import enum
from datetime import datetime

class UserRole(str, enum.Enum):
    AGENT = "agent"
    SUPERVISOR = "supervisor"
    CLIENT = "client"

class TransactionStatus(str, enum.Enum):
    EN_ATTENTE = "en_attente"
    VALIDEE = "validee"
    ANNULEE = "annulee"

class ServiceType(str, enum.Enum):
    RIA = "ria"
    WESTERN_UNION = "western_union"
    MONEYGRAM = "moneygram"

class User(Document):
    email: EmailStr
    nom: str
    prenom: str
    telephone: Optional[str] = None
    role: UserRole
    hashed_password: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    # Pour MongoDB, les relations sont généralement gérées par référence d'id
    transactions_as_agent: Optional[List[str]] = None  # Liste d'ObjectId sous forme de str
    transactions_as_client: Optional[List[str]] = None

    class Settings:
        name = "users"

class Service(Document):
    nom: ServiceType
    description: Optional[str] = None
    commission_rate: float = 0.0  # Taux de commission en pourcentage
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    transactions: Optional[List[str]] = None  # Liste d'ObjectId sous forme de str

    class Settings:
        name = "services"

class TauxChange(Document):
    devise_source: str  # EUR, USD, CAD, etc.
    devise_destination: str
    taux: float
    date_effective: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = True
    transactions: Optional[List[str]] = None  # Liste d'ObjectId sous forme de str

    class Settings:
        name = "taux_change"

class Transaction(Document):
    numero_transaction: str
    # Informations client
    client_id: str  # ObjectId sous forme de str
    nom_beneficiaire: str
    prenom_beneficiaire: str
    telephone_beneficiaire: Optional[str] = None
    pays_destination: str
    # Informations financières
    montant_envoye: float
    devise_source: str
    montant_recu: float
    devise_destination: str
    commission: float = 0.0
    # Informations service
    service_id: str  # ObjectId sous forme de str
    agent_id: str  # ObjectId sous forme de str
    taux_change_id: Optional[str] = None  # ObjectId sous forme de str
    # Statut et suivi
    statut: TransactionStatus = TransactionStatus.EN_ATTENTE
    notes: Optional[str] = None
    reference_externe: Optional[str] = None  # Référence du service externe (RIA, WU, MG)
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    date_validation: Optional[datetime] = None
    date_annulation: Optional[datetime] = None
    # Relations
    logs: Optional[List[str]] = None  # Liste d'ObjectId sous forme de str

    class Settings:
        name = "transactions"

class TransactionLog(Document):
    transaction_id: str  # ObjectId sous forme de str
    action: str  # CREATED, VALIDATED, CANCELLED, UPDATED
    ancien_statut: Optional[str] = None
    nouveau_statut: Optional[str] = None
    user_id: Optional[str] = None  # ObjectId sous forme de str
    details: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    # Relations
    # transaction: str (id) et user: str (id) déjà référencés ci-dessus

    class Settings:
        name = "transaction_logs"

class AlerteActivite(Document):
    user_id: str  # ObjectId sous forme de str
    type_alerte: str  # TENTATIVES_MULTIPLES, SEUIL_DEPASSE, ACTIVITE_SUSPECTE
    description: str
    niveau_gravite: str = "MEDIUM"  # LOW, MEDIUM, HIGH, CRITICAL
    is_resolved: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    resolved_at: Optional[datetime] = None
    # Relations
    # user: str (id) déjà référencé ci-dessus

    class Settings:
        name = "alertes_activite"
