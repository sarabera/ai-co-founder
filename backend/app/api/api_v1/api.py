from fastapi import APIRouter
from app.api.api_v1.endpoints import auth, startups, chat, documents, scoring, analytics

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(startups.router, prefix="/startups", tags=["startups"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(scoring.router, prefix="/scoring", tags=["scoring"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
