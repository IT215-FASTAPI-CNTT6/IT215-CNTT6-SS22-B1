from ex01.app.db.database import Base
from sqlalchemy import Column, Integer, String

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key= True, autoincrement= True)
    username = Column(String(100), nullable= False, unique= True)
    hashed_password = Column(String(255), nullable= False)