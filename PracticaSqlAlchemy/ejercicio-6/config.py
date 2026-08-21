from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine, text

class Base(DeclarativeBase):
    pass

DATABASE_HOST = "localhost"
DATABASE_PORT = "5432"
DATABASE_NAME = "postgres"
DATABASE_USER = "postgres"
DATABASE_PASSWORD = "1234"


DATABASE_URL = (
    f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PASSWORD}"
    f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
)

engine = create_engine(DATABASE_URL)

def get_engine():
    return engine

def get_connection():
    return engine.connect()
