from fastapi import FastAPI

from backend.app.api.routes import chat, classification, gamification, impact
from backend.app.core.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")

app.include_router(classification.router, prefix="/api/v1", tags=["classification"])
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])
app.include_router(gamification.router, prefix="/api/v1", tags=["gamification"])
app.include_router(impact.router, prefix="/api/v1", tags=["impact"])


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}
