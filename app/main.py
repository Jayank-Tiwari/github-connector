from fastapi import FastAPI
from app.github.routes import router as github_router

app = FastAPI(title="GitHub Connector")

app.include_router(github_router)
