import os
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agent import auditor_agent
from models import FloodRiskReport
from dotenv import load_dotenv
load_dotenv()

class AuditRequest(BaseModel):
    latitude: float = Field(..., examples=[24.8333], description="Latitude of the location.")
    longitude: float = Field(..., examples=[67.1333], description="Longitude of the location.")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    yield


app = FastAPI(
    title="Sponge City Urban Risk Auditor",
    version="1.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        os.getenv("FRONTEND_ORIGIN", ""),
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Ops"])
async def health_check() -> dict:
    return {"status": "ok"}


@app.post("/audit", response_model=FloodRiskReport, status_code=200, tags=["Risk Audit"])
async def audit_location(request: AuditRequest) -> FloodRiskReport:
    """
    Accepts lat/lon coordinates. The agent reverse-geocodes them,
    fetches elevation, scrapes flood news, and returns a FloodRiskReport.
    """
    prompt = f"Assess flood risk for coordinates: latitude={request.latitude}, longitude={request.longitude}"
    try:
        run_response = auditor_agent.run(prompt)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Agent execution failed: {exc}") from exc

    raw = run_response.content

    if isinstance(raw, FloodRiskReport):
        return raw
    if isinstance(raw, dict):
        try:
            return FloodRiskReport(**raw)
        except Exception as exc:
            raise HTTPException(status_code=500, detail=f"Schema validation failed: {exc}") from exc

    raise HTTPException(status_code=500, detail=f"Unexpected content type: {type(raw).__name__}")