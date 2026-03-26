from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.user import UserCreate, UserLogin
from app.dependencies import get_db
from app.repositories.user_repo import UserRepository
from app.services.auth_service import AuthService
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

@router.post("/register")
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    service = AuthService(UserRepository(db))
    try:
        await service.register(user.email, user.password)
        return {"msg": "User Created."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    service = AuthService(UserRepository(db))

    try:
        token = await service.login(form_data.username, form_data.password)
        return {"access_token": token, "token_type": "bearer"}
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    
    