from sqlalchemy import Column,Integer,String,Boolean
from app.database import Base

class Task(Base): #create table
    __tablename__ = "tasks"

    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,nullable=False)
    description = Column(String,nullable=True)
    priority = Column(Integer,nullable=False)
    completed = Column(Boolean,nullable=False)
