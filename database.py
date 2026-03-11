

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-097b2c7cf1d44319920b2bda4069370e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyNDg5MjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkZGRmLTNkMDEtNzNjNS04N2YxLTQ4MTA2MGFiNWFmNCJdfSwicnciOnsibnMiOlsiMDE5Y2RkZGYtM2QwMS03M2M1LTg3ZjEtNDgxMDYwYWI1YWY0Il19fSwicmlkIjoiZmRiMjc1NTYtMGZiNS00ZmE3LWFkMjItMTRhZjZmZDcxMDVkIn0.LlTa09BJApVybKQQFGoUdjywKNlDnwa2PS1XXT1FsdO_DzEqJ0b5uTRqAmQAajwZqi5NP9K3ima-fx-6RknXDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

