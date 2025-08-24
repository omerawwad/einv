from fastapi import FastAPI
from app.api.v1 import router as v1_router
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("------------------ Application Started ------------------")
    yield
    print("------------------ Application Stopped ------------------")



app = FastAPI(
    title="SMT: Smart Money Tracker", 
    version="1.0.0", 
    description="A FastAPI application for tracking spendings.",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
    )

app.include_router(v1_router, prefix="/api/v1", tags=["Latest APIs (version 1.0.0)"])