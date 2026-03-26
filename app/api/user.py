from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from fastapi import Security

router = APIRouter()

@router.get("/me")
async def get_me(user = Security(get_current_user)):
    return {"id": user.id, "email": user.email}