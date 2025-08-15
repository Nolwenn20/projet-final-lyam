from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from app.models import UserRole, TransactionStatus, ServiceType

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    nom: str
    prenom: str
    telephone: Optional[str] = None
    role: UserRole

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    nom: Optional[str] = None
    prenom: Optional[str] = None
    telephone: Optional[str] = None
    is_active: Optional[bool] = None

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Service Schemas
class ServiceBase(BaseModel):
    nom: ServiceType
    description: Optional[str] = None
    commission_rate: float = 0.0

class ServiceCreate(ServiceBase):
    pass

class Service(ServiceBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Taux de Change Schemas
class TauxChangeBase(BaseModel):
    devise_source: str = Field(..., min_length=3, max_length=3)
    devise_destination: str = Field(..., min_length=3, max_length=3)
    taux: float = Field(..., gt=0)

class TauxChangeCreate(TauxChangeBase):
    pass

class TauxChange(TauxChangeBase):
    id: int
    date_effective: datetime
    is_active: bool

    class Config:
        from_attributes = True

# Transaction Schemas
class TransactionBase(BaseModel):
    nom_beneficiaire: str
    prenom_beneficiaire: str
    telephone_beneficiaire: Optional[str] = None
    pays_destination: str
    montant_envoye: float = Field(..., gt=0)
    devise_source: str = Field(..., min_length=3, max_length=3)
    devise_destination: str = Field(..., min_length=3, max_length=3)
    service_id: int
    notes: Optional[str] = None

class TransactionCreate(TransactionBase):
    client_id: int

class TransactionUpdate(BaseModel):
    statut: Optional[TransactionStatus] = None
    notes: Optional[str] = None
    reference_externe: Optional[str] = None

class Transaction(TransactionBase):
    id: int
    numero_transaction: str
    client_id: int
    montant_recu: float
    commission: float
    agent_id: int
    taux_change_id: Optional[int] = None
    statut: TransactionStatus
    reference_externe: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    date_validation: Optional[datetime] = None
    date_annulation: Optional[datetime] = None

    # Relations
    client: Optional[User] = None
    agent: Optional[User] = None
    service: Optional[Service] = None
    taux_change: Optional[TauxChange] = None

    class Config:
        from_attributes = True

# Transaction Log Schemas
class TransactionLogBase(BaseModel):
    action: str
    ancien_statut: Optional[str] = None
    nouveau_statut: Optional[str] = None
    details: Optional[str] = None

class TransactionLogCreate(TransactionLogBase):
    transaction_id: int
    user_id: int

class TransactionLog(TransactionLogBase):
    id: int
    transaction_id: int
    user_id: Optional[int] = None
    timestamp: datetime

    class Config:
        from_attributes = True

# Alerte Schemas
class AlerteActiviteBase(BaseModel):
    type_alerte: str
    description: str
    niveau_gravite: str = "MEDIUM"

class AlerteActiviteCreate(AlerteActiviteBase):
    user_id: Optional[int] = None

class AlerteActivite(AlerteActiviteBase):
    id: int
    user_id: Optional[int] = None
    is_resolved: bool
    created_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Search and Filter Schemas
class TransactionFilter(BaseModel):
    client_id: Optional[int] = None
    agent_id: Optional[int] = None
    service_id: Optional[int] = None
    statut: Optional[TransactionStatus] = None
    pays_destination: Optional[str] = None
    devise_source: Optional[str] = None
    devise_destination: Optional[str] = None
    date_debut: Optional[datetime] = None
    date_fin: Optional[datetime] = None
    montant_min: Optional[float] = None
    montant_max: Optional[float] = None

# Dashboard Schemas
class StatistiquesTransactions(BaseModel):
    total_transactions: int
    total_montant_envoye: float
    total_montant_recu: float
    total_commission: float
    transactions_par_statut: dict
    transactions_par_service: dict
    transactions_par_pays: dict
    transactions_par_devise: dict

class StatistiquesPeriode(BaseModel):
    periode: str
    statistiques: StatistiquesTransactions

# Receipt Schemas
class ReceiptData(BaseModel):
    transaction: Transaction
    format_type: str = "PDF"  # PDF or JSON
