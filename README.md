# MillMaster AI (Enterprise V4.2)
**Intelligent Operations & Predictive Maintenance Dashboard**

MillMaster AI is an enterprise-grade monitoring platform for sugar manufacturing. It features a high-performance React frontend and a production-ready FastAPI backend with a live industrial telemetry simulator.

---

## 🌟 Hackathon Demo Features
- **12+ Industrial Modules**: Zero-Touch Ops, Predictive Maintenance, Cane Quality AI, Analytics/ROI, Human-AI Control Matrix, and more.
- **Live Telemetry Engine**: Background simulator fluctuates metrics every 5s for a "Live" demo experience.
- **Anomaly Engine**: Randomized industrial faults (High Vibration, pH drop) trigger real-time alerts.
- **AI Copilot**: Rule-based industrial advisor for system diagnostics.

---

## 🚀 Quick Start Guide

### 1. Frontend Setup (React)
```bash
# From the root directory:
npm install          # Install dependencies
npm run dev          # Start local development server
```
- **Access**: [http://localhost:5173](http://localhost:5173)
- **Admin PIN**: `1234`

### 2. Backend Setup (FastAPI)
The backend uses a zero-config SQLite fallback by default for easy demoing.

```bash
cd backend

# Create Virtual Environment
python -m venv venv

# Activate Virtual Environment
# Windows:
.\venv\Scripts\activate
# Linux/macOS:
# source venv/bin/activate

# Install Backend Dependencies
pip install -r requirements.txt

# Seed Sample Data (Optional but Recommended)
python seed.py

# Start the API Server
uvicorn app.main:app --reload --port 8000
```
- **Live Docs (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

---

## 🛠 Tech Stack
- **Frontend**: React 18, Vite, Tailwind CSS, Lucide Icons, Context API.
- **Backend**: FastAPI (Python 3.12), SQLAlchemy (Async), Pydantic v2.
- **Database**: SQLite (Local Dev) / PostgreSQL (Production ready).
- **Simulation**: Custom Async Telemetry Engine & Anomaly Generator.

---

## 📂 Project Structure
```text
├── src/                 # React Frontend (UI, Components, Context)
├── backend/             # FastAPI Backend
│   ├── app/
│   │   ├── simulator/   # Live Telemetry Heartbeat
│   │   ├── routes/      # 12+ API Module Routers
│   │   ├── services/    # Industrial Business Logic
│   │   └── models/      # Database Entities
│   ├── seed.py          # Demo Data Seeder
│   └── .env             # Configuration (USE_SQLITE=true)
```

---

## 📡 Key API Endpoints
| Category | Endpoint |
|---|---|
| **Live Metrics** | `GET /api/zero-touch/metrics` |
| **Faults** | `GET /api/zero-touch/exceptions` |
| **Prediction** | `GET /api/maintenance/health` |
| **AI Copilot** | `POST /api/copilot/query` |
| **Dashboard** | `GET /api/dashboard/summary` |

---
*Developed for industrial excellence. Built for the future of automated refining.*


