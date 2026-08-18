from fastapi import APIRouter, status, Depends, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from ex01.app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from ex01.app.db.database import get_db
from sqlalchemy.orm import Session
from ex01.app.services import user
from ex01.app.core.security import decode_access_token

router_auth = APIRouter(
    prefix= "/api",
    tags= ["Authentication"]
)
bearer_scheme = HTTPBearer(auto_error=False)

# phần 1
@router_auth.post("/register", status_code= status.HTTP_201_CREATED, response_model= UserResponse)
def register_user(user_in : UserCreate, db : Session = Depends(get_db)):
    data = user.create_user(db, user_in)
    return data


@router_auth.post("/login", response_model=Token)
def login_user(user_in: UserLogin, db: Session = Depends(get_db)):
    return user.login(db, user_in)


@router_auth.get("/profile")
def get_profile(
    credentials: HTTPAuthorizationCredentials | None = Security(bearer_scheme),
):
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    username = decode_access_token(credentials.credentials)
    return {"message": f"Welcome, {username}!"}

