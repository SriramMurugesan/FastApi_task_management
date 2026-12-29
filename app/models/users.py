from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship
# from app.models.task import 

class User(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True,index=True)
    email=Column(String,unique=True,nullable=False,index=True)
    hashed_password=Column(String,nullable=False)
    tasks = relationship(
        "Task",
        back_populates="owner",
        cascade="all,delete-orphan"
    )
    