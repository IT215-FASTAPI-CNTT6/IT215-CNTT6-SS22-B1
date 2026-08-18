from sqlalchemy.orm import Session
from ex01.app.schemas.user import UserCreate, UserLogin
from ex01.app.models.user import User
from fastapi import HTTPException, status
from ex01.app.core.security import hash_password, verify_password, create_access_token

# Phần 1
def create_user(db : Session, user : UserCreate):
    exist_user = db.query(User).filter(User.username == user.username).first()

    if exist_user:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail= "Username đã tồn tại")

    hashed_password = hash_password(user.password)    

    new_user = User(
        username = user.username,
        hashed_password = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Phần 2 + 3
def login(db: Session, user: UserLogin):
    user_query = db.query(User).filter(User.username == user.username).first()

    if not user_query or not verify_password(user.password, user_query.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    access_token = create_access_token(
        data={"sub": user_query.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }