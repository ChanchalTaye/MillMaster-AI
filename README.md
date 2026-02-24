# MillMaster AI (Enterprise V4.2)
## Intelligent Operations & Predictive Maintenance Platform

MillMaster AI is an enterprise-grade industrial intelligence platform for sugar manufacturing.  
It combines a high-performance React frontend with a production-ready FastAPI backend powered by a live industrial telemetry simulator.

The platform demonstrates:

- Autonomous Operations  
- Predictive Maintenance  
- AI-Assisted Optimization  
- Real-Time Anomaly Detection  
- End-to-End Cane-to-Bag Manufacturing Intelligence  

---

# Repository Setup Guide

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/millmaster-ai.git
cd millmaster-ai
```

---

# Frontend Setup

```bash
cd millmaster-ai
npm install
npm run dev
```

Application URL:  
http://localhost:5173  

Admin PIN:  
1234  

---

# Backend Setup

```bash
cd backend
python -m venv venv
```

### Activate Virtual Environment

Windows:
```bash
.\venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Seed Demo Data (Recommended)

```bash
python seed.py
```

### Start Backend Server

```bash
uvicorn app.main:app --reload --port 8000
```

---

# API Access

Swagger Docs:  
http://localhost:8000/docs  

Health Check:  
http://localhost:8000/health  

---

# Environment Configuration

Create `.env` file inside `backend/`:

### SQLite (Default Demo)

```env
USE_SQLITE=true
DATABASE_URL=sqlite+aiosqlite:///./millmaster.db
SECRET_KEY=supersecretkey
```

### PostgreSQL (Production)

```env
USE_SQLITE=false
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/millmaster
SECRET_KEY=supersecretkey
```

---

# Tech Stack

## Frontend
- React 18  
- Vite  
- Tailwind CSS  
- Context API  
- Recharts  
- Lucide Icons  

## Backend
- FastAPI (Python 3.12)  
- SQLAlchemy (Async)  
- Pydantic v2  
- Modular Service Architecture  

## Database
- SQLite (Demo)  
- PostgreSQL (Production)  

## Simulation Layer
- Async Telemetry Engine  
- Industrial Anomaly Generator  
- AI Confidence Simulation  

---

# Project Structure

```
millmaster-ai/
│
├── src/                         # React Frontend
│   ├── components/
│   ├── pages/
│   ├── context/
│   └── main.jsx
│
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry
│   │   ├── routes/              # API modules
│   │   ├── services/            # Business logic
│   │   ├── simulator/           # Telemetry engine
│   │   ├── models/              # DB models
│   │   ├── schemas/             # Pydantic schemas
│   │   └── utils/
│   │
│   ├── seed.py
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

---

# Core Functional Modules

## 1. Dashboard

High-level plant intelligence providing:

- Total cane processed  
- Average Pol percentage  
- Automation level  
- Overall health index  
- Downtime savings  
- Energy usage  
- System status indicator  

---

## 2. Zero-Touch Operations

Autonomous process monitoring including:

- Feed rate  
- Boiler pressure  
- Pump load  
- Crystallizer Brix  
- Automation mode (Autonomous / Assisted / Manual)  
- Exception tracking with severity monitoring  

---

## 3. Predictive Maintenance

Industrial asset intelligence with:

- Machine health scoring  
- Lifecycle remaining estimation  
- Sensor telemetry monitoring  
- Failure probability forecasting  
- Maintenance scheduling simulation  

---

## 4. Cane Quality Intelligence

AI-powered quality optimization including:

- Real-time Pol percentage tracking  
- Trend analysis & pattern detection  
- Optimization recommendations  
- Cane source intelligence  
- AI confidence scoring  

---

## 5. Process Flow Monitoring

End-to-end stage visibility across:

- Cane Yard  
- Milling  
- Clarification  
- Evaporation  
- Crystallization  
- Bagging  

Each stage includes:

- Operational status  
- Load percentage  
- Temperature monitoring  
- Health indicator  
- Anomaly flag detection  

---

## 6. Analytics and ROI

Business intelligence layer providing:

- Live revenue estimation  
- Production increase percentage  
- ROI payback tracking  
- Carbon reduction metrics  
- Tonnage vs target comparison  
- Efficiency performance grid  

---

## 7. Human vs AI Control Matrix

Operational transparency and control including:

- Automation level per section  
- AI confidence percentage  
- Manual override capability  
- Automatic fallback simulation  

---

## 8. AI Copilot

Industrial diagnostics & recommendation engine via API.

Endpoint:
```
POST /api/copilot/query
```

---

# Key API Endpoints

```
GET  /api/dashboard/summary
GET  /api/zero-touch/metrics
GET  /api/zero-touch/exceptions
GET  /api/maintenance/health
GET  /api/quality/summary
GET  /api/process-flow/stages
GET  /api/analytics/summary
GET  /api/control/matrix
POST /api/copilot/query
```

---

# Running Both Servers Together

Terminal 1 (Frontend):
```bash
npm run dev
```

Terminal 2 (Backend):
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

---

# Production Notes

- SQLite is used for rapid demonstration.
- PostgreSQL is recommended for production.
- Telemetry simulator runs as a background async task.
- Modular architecture supports ML model integration.
- Designed for hackathons, enterprise demos, and industrial AI validation.

---

# Vision

MillMaster AI demonstrates next-generation intelligent manufacturing through:

- Predictive Intelligence  
- Autonomous Control  
- Operational Transparency  
- AI-Augmented Decision Making  

A unified industrial AI platform powering zero-touch sugar manufacturing.
