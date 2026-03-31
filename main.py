from fastapi import FastAPI
from app.api.routes import expenses, health
from app.database import init_db

app = FastAPI(
    title="JA Expenses API",
    description="API for managing expenses",
    version="1.0.0"
)

# Initialize database on startup
@app.on_event("startup")
def on_startup():
    init_db()

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(expenses.router, prefix="/api/v1/expenses", tags=["expenses"])


@app.get("/")
async def root():
    return {
        "message": "Welcome to JA Expenses API",
        "docs": "/docs",
        "health": "/health"
    }
