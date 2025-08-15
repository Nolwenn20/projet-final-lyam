from fastapi import APIRouter
from typing import List, Dict, Any
from app.models import Service

router = APIRouter(prefix="/services", tags=["Services"])

@router.get("/", response_model=List[Dict[str, Any]])
async def read_services():
    """Lister tous les services (MongoDB/Beanie)"""
    try:
        services = await Service.find_all().to_list()
        result = []
        for service in services:
            service_dict = service.dict()
            service_dict["id"] = str(service.id)
            result.append(service_dict)
        return result
    except Exception as e:
        print(f"Erreur dans read_services: {e}")
        return []
