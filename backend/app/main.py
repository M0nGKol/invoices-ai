from fastapi import FastAPI
from app.api import health, invoices

app = FastAPI(title="Invoice API", description="API for managing invoices")

app.include_router(health.router)
app.include_router(invoices.router)