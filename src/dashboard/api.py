from fastapi import FastAPI
from src.dashboard.routers import patterns

app = FastAPI(title="Pipeline Intelligence Dashboard")
app.include_router(patterns.router)
