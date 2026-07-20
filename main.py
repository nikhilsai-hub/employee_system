from fastapi import FastAPI
from database import Base, engine

from routers import auth
from routers import employees
from routers import leave_types
from routers import leave_requests
from routers import leave_balance
from routers import approvals
from routers import reports

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Leave Management System",
    description="Employee Leave Management API using FastAPI & MySQL",
    version="1.0.0"
)

@app.get("/")
def home():

    return {
        "message": "Welcome to Employee Leave Management System API"
    }

app.include_router(auth.router)

app.include_router(employees.router)

app.include_router(leave_types.router)

app.include_router(leave_requests.router)

app.include_router(leave_balance.router)

app.include_router(approvals.router)

app.include_router(reports.router)