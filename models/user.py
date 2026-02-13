import uuid

from sqlalchemy import Integer, Column, String

from db.base import Base


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True,default=lambda: str(uuid.uuid4()))
    email=Column(String, unique=True,nullable=False)
    password = Column(String,nullable=False)