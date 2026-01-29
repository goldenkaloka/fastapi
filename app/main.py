from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.routers import health, upload, query

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="RAG-powered AI study assistant API"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(upload.router, prefix="/api/v1/notes", tags=["notes"])
app.include_router(query.router, prefix="/api/v1/copilot", tags=["copilot"])


@app.on_event("startup")
async def startup_event():
    print(f"🚀 {settings.app_name} v{settings.app_version} starting...")
    print(f"📝 Environment: {settings.environment}")


@app.on_event("shutdown")
async def shutdown_event():
    print("👋 Shutting down...")
