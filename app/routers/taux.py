from fastapi import APIRouter
from typing import List, Dict, Any
from app.models import TauxChange

router = APIRouter(prefix="/taux", tags=["Taux de change"])

@router.get("/", response_model=List[Dict[str, Any]])
async def read_taux():
    """Lister tous les taux de change (MongoDB/Beanie)"""
    try:
        taux = await TauxChange.find_all().to_list()
        result = []
        for t in taux:
            taux_dict = t.dict()
            taux_dict["id"] = str(t.id)
            result.append(taux_dict)
        return result
    except Exception as e:
        print(f"Erreur dans read_taux: {e}")
        return []
