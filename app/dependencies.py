from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.database import AsyncSessionLocal
from app.core.security import decode_token
from app.models.user import User

oauth2_schema = OAuth2PasswordBearer(tokenUrl="/login", scheme_name="JWT Auth")

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

async def get_current_user(token: str = Depends(oauth2_schema), db: AsyncSession = Depends(get_db)):
    try:
        payload = decode_token(token)
        user_id = payload.get("user_id")

        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()


        if not user:
            raise Exception("User not found.")
        
        return user
    except:
        raise HTTPException(status_code=101, detail="Invalid token")


