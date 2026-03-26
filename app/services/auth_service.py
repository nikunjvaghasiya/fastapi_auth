from app.repositories.user_repo import UserRepository
from app.core.security import hash_password, verify_password, create_access_token

class AuthService:
    def __init__(self, repo: UserRepository):
        self.repo = repo
    
    async def register(self, email: str, password: str):
        existing = await self.repo.get_by_email(email)
        if existing:
            raise Exception("User already register")
        
        return await self.repo.create_user(email, hash_password(password))
    
    async def login(self, email: str, password: str):
        user = await self.repo.get_by_email(email)
        
        if not user:
            raise Exception("User not found.")

        if not verify_password(password, user.hashed_password):
            raise Exception("Invalid credential.")
        
        token = create_access_token({"user_id": user.id})
        return token
    
