from pydantic import BaseModel
from typing import List, Dict, Optional, Any


class ZeroTouchMetrics(BaseModel):
    feed_rate: float
    boiler_pressure: float
    pump_load: float
    cryst_brix: float
    sugar_yield: float
    automation_index: float
    ai_confidence: float


class ZeroTouchStatus(BaseModel):
    mode: str
    health: float
    automation_level: float
    active_nodes: int


class ExceptionItem(BaseModel):
    id: str
    type: str
    severity: str
    message: str
    timestamp: str


class InterventionResponse(BaseModel):
    status: str
    message: str


# --- Maintenance ---
class MachineHealth(BaseModel):
    health: float
    vibration: float
    days_to_failure: int


class SensorStatus(BaseModel):
    id: str
    name: str
    value: float
    status: str


# --- Quality ---
class QualitySummary(BaseModel):
    current_pol: float
    avg_5min: float
    accuracy: float
    confidence: float


class QualityOptimization(BaseModel):
    action: str
    delta: str
    expected_gain: str


# --- Analytics ---
class AnalyticsSummary(BaseModel):
    live_revenue: float
    production_increase: float
    roi_payback: str
    carbon_reduction: float
    efficiency: float


# --- Copilot ---
class CopilotQuery(BaseModel):
    question: str


class CopilotResponse(BaseModel):
    analysis: str
    confidence: int
    recommended_action: str
