

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b97177d292cb424cbc62c58470c7fd00-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcwMzAzNzksInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiZjQzLWFlMDEtNzJlMy1hMDljLTEzMDAwMWJiMmVmNCJdfSwicnciOnsibnMiOlsiMDE5ZGJmNDMtYWUwMS03MmUzLWEwOWMtMTMwMDAxYmIyZWY0Il19fSwicmlkIjoiOTJkZTBiMDItMmVmMC00ZjE4LWJmZWItMjQ2NjY1YmQxZjQ3In0.PLRFrcBPlxVQB3wetq7AIcqE_JIKUcxkul-jBSStR_1ZRl0SLjg8RckD8akS5VmuIJGyZPt-ZF3rFTu4wrgZAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

