from contextlib import asynccontextmanager
import asyncio
import logging


import redis.asyncio as aioredis
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from app.config import settings
from app.database import init_db
from app.utils.logger import LoggingMiddleware
from app.routes import (
    dashboard,
    process_flow,
    alerts,
    activity_log,
    machines,
    predict,
    auth,
    zero_touch,
    predictive_maintenance,
    cane_quality,
    analytics,
    human_ai_control,
    copilot,
)
from app.simulator.telemetry_simulator import simulator_engine


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ─── Redis Client (app-level) ────────────────────────────────
redis_client: aioredis.Redis | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global redis_client
    # Startup
    logger.info("🚀 Starting SugarNXT API...")
    await init_db()
    try:
        redis_client = aioredis.from_url(
            settings.REDIS_URL, encoding="utf-8", decode_responses=True
        )
        await redis_client.ping()
        logger.info("✅ Redis connected")
    except Exception as e:
        logger.warning(f"⚠️  Redis unavailable: {e} — running without cache")
        redis_client = None
    app.state.redis = redis_client

    # Start Telemetry Simulator Background Task
    loop = asyncio.get_event_loop()
    app.state.simulator_task = loop.create_task(simulator_engine.start_loop())
    logger.info("📡 Telemetry Simulator background task started")

    yield

    # Shutdown
    if redis_client:
        await redis_client.close()
    
    if hasattr(app.state, 'simulator_task'):
        app.state.simulator_task.cancel()
        logger.info("🛑 Telemetry Simulator stopped")
        
    logger.info("🛑 SugarNXT API shut down")



# ─── App Instance ─────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Production-ready REST API for the SugarNXT Sugar Mill Dashboard",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# ─── Middleware ───────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(LoggingMiddleware)

# ─── Routers ─────────────────────────────────────────────────
API_PREFIX = "/api"

app.include_router(auth.router,         prefix=f"{API_PREFIX}/auth",         tags=["Authentication"])
app.include_router(dashboard.router,    prefix=f"{API_PREFIX}/dashboard",    tags=["Dashboard"])
app.include_router(process_flow.router, prefix=f"{API_PREFIX}",              tags=["Process Flow"])
app.include_router(alerts.router,       prefix=f"{API_PREFIX}/alerts",       tags=["Alerts"])
app.include_router(activity_log.router, prefix=f"{API_PREFIX}/activity-log", tags=["Activity Log"])
app.include_router(machines.router,     prefix=f"{API_PREFIX}/machines",     tags=["Machines"])
app.include_router(predict.router,      prefix=f"{API_PREFIX}/predict",      tags=["AI Predictions"])

# --- Hackathon Expansion Routers ---
app.include_router(zero_touch.router,            prefix=f"{API_PREFIX}/zero-touch",            tags=["Zero-Touch"])
app.include_router(predictive_maintenance.router, prefix=f"{API_PREFIX}/maintenance",           tags=["Maintenance"])
app.include_router(cane_quality.router,          prefix=f"{API_PREFIX}/quality",               tags=["Cane Quality"])
app.include_router(analytics.router,             prefix=f"{API_PREFIX}/analytics",             tags=["Analytics"])
app.include_router(human_ai_control.router,      prefix=f"{API_PREFIX}/control",               tags=["Control Matrix"])
app.include_router(copilot.router,               prefix=f"{API_PREFIX}/copilot",               tags=["Copilot"])



# ─── Health Check ─────────────────────────────────────────────
@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "env": settings.APP_ENV,
        "version": "1.0.0",
    }
