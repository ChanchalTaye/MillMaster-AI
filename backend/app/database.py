import logging
import os

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

logger = logging.getLogger(__name__)

# ─── Pick DB URL ─────────────────────────────────────────────
# If USE_SQLITE=true in .env, use a local SQLite file (no PostgreSQL needed)
_use_sqlite = os.getenv("USE_SQLITE", "false").lower() == "true"
_db_url = "sqlite+aiosqlite:///./sugarnxt_dev.db" if _use_sqlite else settings.DATABASE_URL

# SQLite doesn't support pool_size/max_overflow
_engine_kwargs = {
    "echo": settings.DEBUG,
}
if not _use_sqlite:
    _engine_kwargs.update({"pool_pre_ping": True, "pool_size": 10, "max_overflow": 20})

# ─── Engine ──────────────────────────────────────────────────
engine = create_async_engine(_db_url, **_engine_kwargs)

# ─── Session Factory ─────────────────────────────────────────
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


# ─── Base Model ──────────────────────────────────────────────
class Base(DeclarativeBase):
    pass


# ─── Dependency ──────────────────────────────────────────────
async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


# ─── Table Creation (graceful) ────────────────────────────────
async def init_db():
    try:
        async with engine.begin() as conn:
            from app.models import user, alert, activity_log, machine  # noqa: F401
            await conn.run_sync(Base.metadata.create_all)
        logger.info("✅ Database tables ready")
    except Exception as e:
        logger.warning(
            f"⚠️  Could not connect to database: {e}\n"
            "   Running without DB — endpoints backed by DB will return errors.\n"
            "   Set USE_SQLITE=true in .env for a zero-config local DB."
        )
