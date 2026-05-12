from enum import Enum
from typing import List
from pydantic import BaseModel


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class RawEnvironmentalData(BaseModel):
    latitude: float
    longitude: float
    elevation_m: float
    low_elevation_flag: bool


class NewsContext(BaseModel):
    recent_incidents: List[str]
    infrastructure_notes: List[str]


class FloodRiskReport(BaseModel):
    location_name: str
    risk_score: int
    risk_level: RiskLevel
    reasoning: str
    suggested_interventions: List[str]
    raw_data: RawEnvironmentalData
    news_context: NewsContext