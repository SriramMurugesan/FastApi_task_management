from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# 1. Database URL (SQLite for easy learning; swap this URL for PostgreSQL later)
DATABASE_URL = "sqlite:///./tasks.db"

# 2. Engine: manages the connection pool to the database
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # needed only for SQLite + FastAPI
)

# 3. SessionLocal: factory that creates a new DB session per request
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


# 4. Base: parent class for all SQLAlchemy ORM models (SQLAlchemy 2.x style)
class Base(DeclarativeBase):
    pass


# 5. Yield-based dependency: opens a DB session, gives it to the route, and always closes it
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
