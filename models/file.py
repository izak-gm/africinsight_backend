import uuid

from sqlalchemy import Column, String, Integer

from db.base import Base


class File(Base):
    __tablename__ = 'files'
    id = Column(Integer, primary_key=True,default=lambda: str(uuid.uuid4()))
    fileName = Column(String, nullable=False)
    content_type = Column(String, nullable=False)
    object_name = Column(String, nullable=False)