import asyncio
from datetime import datetime, timedelta
import uuid
import os
from dotenv import load_dotenv

load_dotenv()

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.config import settings
from app.database import Base
from app.models.user import User
from app.models.alert import Alert
from app.models.activity_log import ActivityLog
from app.models.machine import Machine
from app.utils.security import hash_password

# ─── Sample Data ─────────────────────────────────────────────
USERS = [
    {"username": "admin",    "email": "admin@sugarnxt.com",    "password": "Admin@1234",    "role": "admin"},
    {"username": "engineer1","email": "eng1@sugarnxt.com",     "password": "Eng@1234",      "role": "engineer"},
    {"username": "operator1","email": "op1@sugarnxt.com",      "password": "Operator@1234", "role": "operator"},
]

MACHINES = [
    {"name": "Milling Unit 1",      "temperature": 68.5, "vibration": 3.2, "runtime_hours": 4200, "status": "OPERATIONAL"},
    {"name": "Milling Unit 2",      "temperature": 72.1, "vibration": 5.8, "runtime_hours": 6100, "status": "WARNING"},
    {"name": "Clarifier Tank A",    "temperature": 102.3,"vibration": 1.1, "runtime_hours": 3800, "status": "OPERATIONAL"},
    {"name": "Evaporator Body 1",   "temperature": 115.0,"vibration": 2.4, "runtime_hours": 5500, "status": "OPERATIONAL"},
    {"name": "Centrifuge 3",        "temperature": 58.7, "vibration": 9.1, "runtime_hours": 7800, "status": "CRITICAL"},
    {"name": "Crystallizer A",      "temperature": 78.2, "vibration": 1.8, "runtime_hours": 3200, "status": "OPERATIONAL"},
    {"name": "Boiler Unit 1",       "temperature": 185.0,"vibration": 3.5, "runtime_hours": 9100, "status": "WARNING"},
    {"name": "Bagasse Conveyor",    "temperature": 42.0, "vibration": 4.1, "runtime_hours": 2100, "status": "OPERATIONAL"},
]

ALERTS = [
    {"type": "HIGH_VIBRATION",   "message": "Centrifuge 3 vibration exceeds safe threshold (9.1 mm/s)", "severity": "CRITICAL", "action_required": True},
    {"type": "LOW_POL",          "message": "POL reading dropped to 11.2% in Mill B — check cane quality", "severity": "HIGH", "action_required": True},
    {"type": "STEAM_IMBALANCE",  "message": "Steam pressure fluctuation detected in Evaporator Body 2", "severity": "MEDIUM", "action_required": False},
    {"type": "TEMP_SPIKE",       "message": "Boiler Unit 1 temperature above 180°C for 15 minutes", "severity": "HIGH", "action_required": True},
    {"type": "SENSOR_FAULT",     "message": "Clarifier pH sensor offline — using manual readings", "severity": "MEDIUM", "action_required": False},
    {"type": "OVERLOAD",         "message": "Mill drive motor current draw 12% above rated capacity", "severity": "LOW", "action_required": False},
]

ACTIVITY_LOGS = [
    {"action": "Adjusted mill roller pressure from 220 to 240 bar", "performed_by": "AI", "source": "AI"},
    {"action": "Maintenance schedule generated for Centrifuge 3", "performed_by": "AI", "source": "AI"},
    {"action": "Steam flow rate optimized for Evaporator Body 1", "performed_by": "AI", "source": "AI"},
    {"action": "Manual override: Clarifier speed reduced by engineer", "performed_by": "engineer1", "source": "human"},
    {"action": "Shift handover report generated", "performed_by": "operator1", "source": "human"},
    {"action": "Alert acknowledged: STEAM_IMBALANCE resolved", "performed_by": "engineer1", "source": "human"},
    {"action": "POL prediction run — predicted 13.4%", "performed_by": "AI", "source": "AI"},
    {"action": "Machine failure risk assessed — Centrifuge 3 flagged HIGH", "performed_by": "AI", "source": "AI"},
]


async def seed():
    import os
    _use_sqlite = os.getenv("USE_SQLITE", "false").lower() == "true"
    _db_url = "sqlite+aiosqlite:///./sugarnxt_dev.db" if _use_sqlite else settings.DATABASE_URL
    
    _engine_kwargs = {"echo": False}
    if not _use_sqlite:
        _engine_kwargs.update({"pool_pre_ping": True})

    engine = create_async_engine(_db_url, **_engine_kwargs)
    session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)


    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with session_factory() as db:
        # Users
        for u in USERS:
            db.add(User(
                username=u["username"],
                email=u["email"],
                hashed_password=hash_password(u["password"]),
                role=u["role"],
            ))

        # Machines
        for m in MACHINES:
            db.add(Machine(**m))

        # Alerts  
        for i, a in enumerate(ALERTS):
            db.add(Alert(
                type=a["type"],
                message=a["message"],
                severity=a["severity"],
                action_required=a["action_required"],
                timestamp=datetime.utcnow() - timedelta(minutes=i * 15),
            ))

        # Activity Logs
        for i, log in enumerate(ACTIVITY_LOGS):
            db.add(ActivityLog(
                action=log["action"],
                performed_by=log["performed_by"],
                source=log["source"],
                timestamp=datetime.utcnow() - timedelta(minutes=i * 10),
            ))

        await db.commit()

    await engine.dispose()
    print("✅ Database seeded successfully!")
    print("\nDefault credentials:")
    print("  admin     / Admin@1234")
    print("  engineer1 / Eng@1234")
    print("  operator1 / Operator@1234")


if __name__ == "__main__":
    asyncio.run(seed())
