from fastapi import FastAPI
from ex01.app.db.database import Base, engine
from ex01.app.models.user import User
from ex01.app.routers.auth import router_auth

app = FastAPI(
    title= "Manager DevConnect"
)

Base.metadata.create_all(bind= engine)

app.include_router(router_auth)

@app.get("/")
def root():
    return {
        "message" : "API is running"
    }

