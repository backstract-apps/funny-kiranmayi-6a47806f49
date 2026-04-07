

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e660d0be1d7a46dfba1bb5a55473d4fa-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1NjUzMzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2N2YwLWJmMDEtN2IyZi05ZTBmLTYyNzUwNTI2OWFiYiJdfSwicnciOnsibnMiOlsiMDE5ZDY3ZjAtYmYwMS03YjJmLTllMGYtNjI3NTA1MjY5YWJiIl19fSwicmlkIjoiNDEzZjU4YzgtMDc1NS00ZjU1LWJkZWUtN2Q4MDE4ZmU0MWZjIn0.22lnZ5ncitw3khO6hlDq9q_bk2fPI7XO-ZRgWAB2FDuXiM6npoyIlXlKTxuQ2_4s9vnsj6TSalULHFSixmVBBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

