from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.users import User

class Task(Base): #create table
    __tablename__ = "tasks"

    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,nullable=False)
    description = Column(String,nullable=True)
    priority = Column(Integer,nullable=False)
    completed = Column(Boolean,nullable=False)
    user_id = Column(Integer,ForeignKey(User.id),nullable=False)
    owner = relationship("User",back_populates="task")
    
