from sqlmodel import create_engine
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://wallet_user:password@localhost:5432/wallet_db")
engine = create_engine(DATABASE_URL, echo=True)