# fastapi_trading_app/testing_database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base

# SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# Create engine and session for testing
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables in the test database
Base.metadata.create_all(bind=engine)
