from fastapi import APIRouter
from app.api.routes import auth, users, documents, sidekick, roadmaps, insights, diagnostics, events

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(sidekick.router, prefix="/sidekick", tags=["sidekick"])
api_router.include_router(roadmaps.router, prefix="/roadmaps", tags=["roadmaps"])
api_router.include_router(insights.router, prefix="/insights", tags=["insights"])
api_router.include_router(diagnostics.router, prefix="/diagnostics", tags=["diagnostics"])
api_router.include_router(events.router, prefix="/events", tags=["events"])
