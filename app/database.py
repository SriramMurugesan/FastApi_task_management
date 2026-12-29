import os
from dotenv import load_dotenv
from sqlalchemy  import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(  # make session with the database// session factory 
    bind=engine,
    autocommit=False,
    autoflush=False
)
class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal() # session factory

    try:
        yield db
    finally:
        db.close()


