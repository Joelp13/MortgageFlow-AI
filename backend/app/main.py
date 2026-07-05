from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.init_db import initialize_database
from app.api.routes import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create database tables on application startup
    initialize_database()

    yield


app = FastAPI(
    title="CEDX Mortgage AI Platform",
    version="1.0.0",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

@app.get("/")
def root():

    return {
        "message": "CEDX Mortgage AI Platform",
        "status": "running",
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "environment": "development",
        "version": "1.0.0",
    }