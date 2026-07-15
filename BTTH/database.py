from sqlalchemy import create_engine 
from fastapi import Depends
from typing import Annotated
from sqlalchemy.orm import declarative_base, Session, sessionmaker

URL_DATABASE = "mysql+pymysql://root:12345678@127.0.0.1:3306/school_db"

engine = create_engine(URL_DATABASE)

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

Base = declarative_base()

def create_data():
    Base.metadata.create_all(bind=engine)

def get_db():
    db =SessionLocal()
    try:
        yield db 
    finally:
        db.close()
        
database = Annotated[Session, Depends(get_db)]