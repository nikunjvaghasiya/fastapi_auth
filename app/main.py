from fastapi import FastAPI
from app.db.database import engine, Base
from app.api import auth, user
from fastapi.openapi.utils import get_openapi

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(auth.router)
app.include_router(user.router)

@app.get("/")
async def root():
    return {"msg": "API Running..."}