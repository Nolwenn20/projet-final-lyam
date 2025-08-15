from fastapi import APIRouter
from typing import List, Dict, Any
from app.models import User

router = APIRouter(prefix="/users", tags=["Utilisateurs"])

@router.get("/", response_model=List[Dict[str, Any]])
async def read_users():
    """Lister tous les utilisateurs (MongoDB/Beanie)"""
    try:
        users = await User.find_all().to_list()
        result = []
        for user in users:
            user_dict = user.dict()
            user_dict["id"] = str(user.id)
            result.append(user_dict)
        return result
    except Exception as e:
        print(f"Erreur dans read_users: {e}")
        return []
