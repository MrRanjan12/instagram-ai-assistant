import os
import logging
from pathlib import Path
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import posts, analytics, chat, webhook
from app.db.database import engine
from app.db.models import Base
from app.services.scheduler import start_scheduler

# =========================
# LOGGING
# =========================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =========================
# ENV LOAD
# =========================
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# =========================
# LIFESPAN
# =========================
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting Instagram Assistant API...")

    try:
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Database ready.")
    except Exception as e:
        logger.error(f"❌ DB error: {e}")

    start_scheduler()
    logger.info("✅ Scheduler started.")

    yield
    logger.info("🛑 Shutdown complete.")

# =========================
# APP
# =========================
app = FastAPI(
    title="Instagram Headless Assistant",
    version="1.0.0",
    lifespan=lifespan
)

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# ROUTES
# =========================
app.include_router(posts.router, prefix="/posts", tags=["Posts"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])

# ⚠️ IMPORTANT FIX: NO PREFIX FOR WEBHOOK
app.include_router(webhook.router, tags=["Webhooks"])


# =========================
# HEALTH CHECK
# =========================
@app.get("/health")
def health():
    return {
        "status": "ok",
        "env": os.getenv("ENVIRONMENT", "production")
    }