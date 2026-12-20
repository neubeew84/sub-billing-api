from fastapi import FastAPI
from app.routers.plans import router as plan_router

app = FastAPI(
    title="Subscription Billing API", 
    description="API для управления подписками и тарифами", 
    version="0.1.0"
)

@app.get("/health")
def get_health():
    return {
        "status": "ok"
    }

app.include_router(plan_router)