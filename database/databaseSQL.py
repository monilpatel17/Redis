from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# we will create an URL for database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# Create the database engine (helps to connect to database)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args = {"check_same_thread": False}
)

# Create a SessionLocal class for database sessions 
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

# create a base class
Base = declarative_base()


