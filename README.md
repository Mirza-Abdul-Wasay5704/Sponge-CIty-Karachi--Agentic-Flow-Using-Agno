# 🌍 Sponge City Urban Risk Auditor

A modern AI-powered flood risk assessment application that analyzes urban areas for flood vulnerability using the **Agno Agentic Framework**. This project demonstrates a production-grade implementation of multi-tool agent orchestration with structured outputs.

## 📋 Table of Contents

- [Overview](#overview)
- [What is Agno Agentic Framework](#what-is-agno-agentic-framework)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Running the Project](#running-the-project)
- [How It Works](#how-it-works)
- [API Reference](#api-reference)
- [Configuration](#configuration)
- [Development](#development)

---

## Overview

**Sponge City Urban Risk Auditor** is a web application that assesses flood risk for any urban location by analyzing:

- **Terrain elevation** from OpenMeteo API
- **Geolocation context** via reverse geocoding (Nominatim/OpenStreetMap)
- **Recent flood incidents & news** through DuckDuckGo search
- **Smart risk scoring** with multi-factor evaluation

The application returns a structured `FloodRiskReport` with a risk score (1-10), risk level classification, detailed reasoning, and location-specific intervention recommendations.

---

## What is Agno Agentic Framework

### Overview

[**Agno**](https://github.com/phidiax/agno) is a lightweight, production-ready Python framework for building AI agents with structured tool orchestration. It enables developers to create intelligent agents that can reason, plan, and execute multi-step tasks by leveraging Large Language Models (LLMs) with deterministic tool calling.

### Core Concepts

#### 1. **Agents**
An `Agent` is the core orchestrator that combines:
- An LLM (e.g., GPT-4, Claude)
- A set of tools the agent can invoke
- System instructions that guide the agent's behavior
- Optional structured output schemas for type-safe responses

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat

agent = Agent(
    name="MyAgent",
    model=OpenAIChat(id="gpt-4"),
    tools=[...],
    instructions=[...],
    output_schema=MyOutputModel,
)
response = agent.run("Your task here")
```

#### 2. **Tools**
Tools are functions the agent can call to interact with external systems. Agno integrates popular APIs:
- **DuckDuckGoTools**: Web & news search
- **PythonTools**: Execute Python code
- **FileTools**: Read/write files
- **HTTPTools**: Make HTTP requests
- **Custom tools**: Define your own via `@tool` decorator

In this project, we use:
- `DuckDuckGoTools` for flood-related news searches
- Custom `get_environmental_data()` for elevation & geocoding

#### 3. **Structured Outputs**
Agno supports structured outputs via `output_schema` and `structured_outputs=True`, ensuring the agent always returns valid, type-safe responses:

```python
agent = Agent(
    output_schema=FloodRiskReport,
    structured_outputs=True,
    ...
)
# Response is guaranteed to be a FloodRiskReport instance
report: FloodRiskReport = agent.run(prompt)
```

#### 4. **Tool Calling with Limits**
Agents have a configurable `tool_call_limit` to prevent infinite loops:
```python
agent = Agent(tool_call_limit=8, ...)
```

#### 5. **System Instructions**
Clear, step-by-step instructions guide the agent's reasoning:
```python
instructions = [
    "Step 1: Call tool X with input Y",
    "Step 2: Process results and call tool Z",
    "Step 3: Return structured output",
]
```

### Why Agno?

✅ **Lightweight & Fast**: Minimal dependencies, quick execution  
✅ **Type-Safe**: Structured outputs ensure schema compliance  
✅ **Tool Orchestration**: Built-in support for multiple tools with error handling  
✅ **Production-Ready**: Error handling, retries, and debugging modes  
✅ **Flexible**: Works with any OpenAI-compatible LLM  
✅ **Extensible**: Easy to add custom tools and models  

### In This Project

The **Sponge City Auditor** agent (`backend/agent.py`):
- Takes latitude/longitude coordinates
- Orchestrates 3 sequential tool calls:
  1. Fetch environmental data (elevation, geolocation)
  2. Search for flood news and incidents
  3. Process results and compute risk scores
- Returns a structured `FloodRiskReport` with guaranteed schema

---

## Key Features

🎯 **Intelligent Risk Assessment**
- Multi-factor risk scoring algorithm
- Elevation analysis (low-lying areas = higher risk)
- Recent incident detection via news search
- Infrastructure vulnerability assessment

🔗 **Agent-Driven Workflow**
- Agno orchestrates all data retrieval and processing
- Structured outputs guarantee consistent JSON responses
- Tool call limits prevent infinite loops
- Detailed reasoning for risk decisions

🗺️ **Geolocation Intelligence**
- Reverse geocoding for human-readable area names
- Accurate elevation from terrain data
- Global coverage (any lat/lon pair)

📰 **Real-Time Flood Intelligence**
- Web & news search integration
- Recent incident extraction
- Infrastructure notes from search results

💾 **Structured Responses**
- Type-safe Pydantic models
- Consistent schema across all requests
- Easy frontend integration

🖥️ **Modern Web Interface**
- React + Vite frontend
- Real-time error handling
- Interactive risk visualization
- Multiple detail panels for deeper insights

---

## Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React)                         │
│  Input: Latitude/Longitude  →  Display: Risk Report & Insights  │
└─────────────────┬───────────────────────────────────────────────┘
                  │ HTTP POST /api/audit
                  ↓
┌─────────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                             │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │         Agno Agent (SpongeCity Risk Auditor)            │   │
│  │                                                          │   │
│  │  1. get_environmental_data(lat, lon)                    │   │
│  │     ├─→ Nominatim API (reverse geocoding)              │   │
│  │     └─→ Open-Meteo API (elevation)                     │   │
│  │                                                          │   │
│  │  2. DuckDuckGoTools.search()                            │   │
│  │     └─→ Web search for flood incidents                 │   │
│  │                                                          │   │
│  │  3. Compute Risk Score & Generate Report                │   │
│  │     └─→ Return FloodRiskReport (structured)            │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────┬───────────────────────────────────────────────┘
                  │ HTTP Response (FloodRiskReport JSON)
                  ↓
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend Display                             │
│  - Risk Scorecard (Score + Level)                               │
│  - Context Panel (Elevation, Location, Incidents)               │
│  - Interventions (3 location-specific recommendations)          │
│  - Tool Call Results (Raw API data)                             │
└─────────────────────────────────────────────────────────────────┘
```

### Data Flow

1. **User Input** → Latitude/Longitude coordinates
2. **Frontend Request** → POST `/api/audit` with coordinates
3. **Agent Execution**:
   - Tool 1: Fetch environment data (elevation, location name)
   - Tool 2: Search for flood-related news
   - Tool 3: Process results with risk algorithm
4. **Structured Output** → `FloodRiskReport` JSON
5. **Frontend Display** → Multi-panel visualization

---

## Project Structure

```
agno-mini-proj/
├── backend/
│   ├── agent.py              # Agno agent definition & system instructions
│   ├── main.py               # FastAPI app & /audit endpoint
│   ├── models.py             # Pydantic models (FloodRiskReport, RiskLevel, etc.)
│   ├── tools.py              # Custom tools (get_environmental_data)
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Example environment variables
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main React component
│   │   ├── App.css            # App styling
│   │   ├── main.jsx           # React entry point
│   │   ├── index.css          # Global styles
│   │   └── components/
│   │       ├── RiskScorecard.jsx/.css    # Risk score display
│   │       ├── ContextPanel.jsx/.css     # Location & data context
│   │       ├── Interventions.jsx/.css    # Risk mitigation recommendations
│   │       └── ToolCallResults.jsx/.css  # Raw tool data explorer
│   ├── index.html            # HTML entry point
│   ├── package.json          # Node.js dependencies
│   ├── vite.config.js        # Vite build configuration
│   └── .env.example          # Example environment variables
│
└── README.md                  # This file
```

---

## Tech Stack

### Backend

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Framework** | FastAPI | REST API server |
| **Server** | Uvicorn | ASGI server |
| **Agent** | Agno 2.6.5+ | Multi-tool orchestration |
| **LLM** | OpenAI GPT-4 | Language model for agent |
| **Tools** | DuckDuckGo, Open-Meteo, Nominatim | Data retrieval |
| **Validation** | Pydantic 2.7+ | Schema validation & type hints |
| **HTTP** | httpx, requests | External API calls |
| **Env** | python-dotenv | Configuration management |

### Frontend

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Framework** | React 18.2 | UI library |
| **Build Tool** | Vite 5.0 | Fast bundler & dev server |
| **HTTP Client** | Axios | API requests |
| **Styling** | CSS3 | Component styling |

### External APIs

| Service | Purpose | Used By |
|---------|---------|---------|
| **OpenAI** | GPT-4 model | Agno Agent |
| **Open-Meteo** | Elevation data | Tool: `get_environmental_data` |
| **Nominatim (OSM)** | Reverse geocoding | Tool: `get_environmental_data` |
| **DuckDuckGo** | Web & news search | Agno Tool: `DuckDuckGoTools` |

---

## Setup & Installation

### Prerequisites

- **Python 3.9+** (recommend 3.11+)
- **Node.js 18+** & npm
- **OpenAI API key** (with GPT-4 access)

### 1. Clone & Navigate

```bash
cd "c:\Wavetec Projects\Agno Mini Proj"
```

### 2. Backend Setup

#### Create Virtual Environment
```bash
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Or Windows CMD
python -m venv .venv
.venv\Scripts\activate
```

#### Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

#### Configure Environment
Create a `.env` file in the `backend/` directory:
```bash
# Required
OPENAI_API_KEY=sk-...your-key...

# Optional
FRONTEND_ORIGIN=http://localhost:5173
```

### 3. Frontend Setup

```bash
cd frontend
npm install
```

---

## Running the Project

### Option 1: Development Mode (Recommended)

#### Terminal 1: Backend Server
```bash
cd backend
python -m uvicorn main:app --reload --port 8000
```
- Server runs at `http://localhost:8000`
- API docs available at `http://localhost:8000/docs`

#### Terminal 2: Frontend Dev Server
```bash
cd frontend
npm run dev
```
- App runs at `http://localhost:5173`
- Automatically proxies `/api/` requests to `http://localhost:8000`

#### Terminal 3: Test the API (Optional)
```bash
# Health check
curl http://localhost:8000/health

# Test audit endpoint
curl -X POST http://localhost:8000/audit \
  -H "Content-Type: application/json" \
  -d '{"latitude": 24.8333, "longitude": 67.1333}'
```

### Option 2: Production Build

#### Build Frontend
```bash
cd frontend
npm run build
```

#### Run Backend (Vite routes to backend)
```bash
cd backend
python -m uvicorn main:app --port 8000
```

---

## How It Works

### Step-by-Step Execution

#### 1. **User Request**
User enters latitude/longitude in the web interface and clicks "Analyze Risk".

#### 2. **API Request**
Frontend sends POST request to `/api/audit`:
```json
{
  "latitude": 24.8333,
  "longitude": 67.1333
}
```

#### 3. **Agent Initialization**
The Agno agent starts with system instructions (see `backend/agent.py`):
```python
auditor_agent.run("Assess flood risk for coordinates: latitude=24.8333, longitude=67.1333")
```

#### 4. **Tool Call 1: Environmental Data**
Agent calls `get_environmental_data(24.8333, 67.1333)`:
- **Nominatim API**: Reverse geocodes → `"Karachi, Pakistan"`
- **Open-Meteo API**: Fetches elevation → `5.2 meters` (low-lying area!)

#### 5. **Tool Call 2: News Search**
Agent calls `DuckDuckGoTools.search()`:
```
Query: "Karachi flood waterlogging, rain news, urban flooding 2025 OR 2026"
```
Returns recent incidents and infrastructure notes from search results.

#### 6. **Risk Calculation**
Agent processes data per instructions:
- Elevation < 10m → +3 points
- Each incident → +1 point (capped at +3)
- Poor infrastructure → +1 point
- Final score: clamped to [1, 10]

Example: Elevation=5m (+3) + 2 incidents (+2) = **5 points → "Medium" risk**

#### 7. **Structured Output**
Agent returns `FloodRiskReport`:
```python
FloodRiskReport(
    location_name="Karachi, Pakistan",
    risk_score=5,
    risk_level="Medium",
    reasoning="Low elevation (5.2m) combined with 2 recent flood incidents...",
    suggested_interventions=[
        "Improve stormwater drainage in low-lying areas",
        "Establish early warning systems for monsoon season",
        "Plant mangrove forests along coastal areas"
    ],
    raw_data=RawEnvironmentalData(...),
    news_context=NewsContext(...)
)
```

#### 8. **Frontend Display**
React components render:
- **RiskScorecard**: Score badge + risk level
- **ContextPanel**: Location name, elevation, incident count
- **Interventions**: 3 specific recommendations
- **ToolCallResults**: Raw API data & search results

---

## API Reference

### Health Check

```http
GET /health
```

**Response:**
```json
{
  "status": "ok"
}
```

---

### Flood Risk Audit

```http
POST /audit
Content-Type: application/json

{
  "latitude": 24.8333,
  "longitude": 67.1333
}
```

**Response:** (200 OK)
```json
{
  "location_name": "Karachi, Pakistan",
  "risk_score": 5,
  "risk_level": "Medium",
  "reasoning": "Low elevation (5.2m) combined with 2 recent flood incidents indicates moderate flood risk...",
  "suggested_interventions": [
    "Improve stormwater drainage in low-lying areas",
    "Establish early warning systems for monsoon season",
    "Plant mangrove forests along coastal areas"
  ],
  "raw_data": {
    "latitude": 24.8333,
    "longitude": 67.1333,
    "elevation_m": 5.2,
    "low_elevation_flag": true
  },
  "news_context": {
    "recent_incidents": [
      "Karachi faces monsoon flooding in 2025",
      "Urban waterlogging affects downtown areas"
    ],
    "infrastructure_notes": [
      "Drainage system overwhelmed",
      "Poor water management"
    ]
  }
}
```

**Error Response:** (502 or 500)
```json
{
  "detail": "Agent execution failed: ..."
}
```

---

### Models

#### `FloodRiskReport`
```python
class FloodRiskReport(BaseModel):
    location_name: str                    # Human-readable location (e.g., "Karachi, Pakistan")
    risk_score: int                       # 1-10 scale
    risk_level: RiskLevel                 # "Low" | "Medium" | "High" | "Critical"
    reasoning: str                        # Detailed explanation of risk assessment
    suggested_interventions: List[str]    # 3 location-specific recommendations
    raw_data: RawEnvironmentalData        # Elevation, geocoding results
    news_context: NewsContext             # Incidents & infrastructure notes
```

#### `RiskLevel`
```python
class RiskLevel(str, Enum):
    LOW = "Low"            # Score 1-3
    MEDIUM = "Medium"      # Score 4-5
    HIGH = "High"          # Score 6-8
    CRITICAL = "Critical"  # Score 9-10
```

#### `RawEnvironmentalData`
```python
class RawEnvironmentalData(BaseModel):
    latitude: float
    longitude: float
    elevation_m: float
    low_elevation_flag: bool
```

#### `NewsContext`
```python
class NewsContext(BaseModel):
    recent_incidents: List[str]      # e.g., ["2025 monsoon floods", "waterlogging reported"]
    infrastructure_notes: List[str]  # e.g., ["poor drainage", "aging infrastructure"]
```

---

## Configuration

### Environment Variables

Create `.env` files in both `backend/` and `frontend/` directories:

#### `backend/.env`
```bash
# Required
OPENAI_API_KEY=sk-...your-openai-api-key...

# Optional
FRONTEND_ORIGIN=http://localhost:5173
DEBUG=true
```

#### `frontend/.env`
```bash
# Optional (if backend is not on localhost:8000)
VITE_API_BASE_URL=http://localhost:8000
```

### Agno Agent Configuration

Edit `backend/agent.py` to customize:

```python
def build_agent() -> Agent:
    return Agent(
        name="SpongeCity Risk Auditor",
        model=OpenAIChat(id="gpt-4"),  # Change model here
        tools=[...],
        instructions=SYSTEM_INSTRUCTIONS,
        output_schema=FloodRiskReport,
        structured_outputs=True,
        tool_call_limit=8,             # Prevent infinite loops
        markdown=False,                # Ensure structured output
        debug_mode=False,              # Set to True for debugging
    )
```

**Key Settings:**
- `tool_call_limit`: Max number of tool invocations (set to 8 to prevent runaway execution)
- `structured_outputs`: Enforce schema compliance (`True` for this project)
- `debug_mode`: Print detailed execution logs (useful for debugging)
- `markdown`: Return markdown (set to `False` for JSON-only output)

---

## Development

### Adding New Tools

1. Define a tool function in `backend/tools.py`:
```python
def my_custom_tool(input_param: str) -> dict:
    """
    Tool description for the agent.
    """
    result = ... # your logic
    return result
```

2. Add to agent in `backend/agent.py`:
```python
tools=[
    get_environmental_data,
    my_custom_tool,  # Add here
    DuckDuckGoTools(...),
]
```

3. Update system instructions to guide agent to use it

### Modifying Risk Scoring

Risk scores are computed in the agent's system instructions (see `backend/agent.py`, `SYSTEM_INSTRUCTIONS`):

```python
"Compute risk_score (1-10):",
"  elevation_m < 10  → +3 pts",
"  each confirmed flood incident → +1 pt (cap +3)",
"  poor drainage/infrastructure reports → +1 pt",
"  elevation_m > 30 and no news → -2 pts",
"  Clamp final score to [1, 10].",
```

Adjust weights or add new factors as needed.

### Debugging

#### Enable Agent Debug Mode
```python
# In backend/agent.py
debug_mode=True,  # Changed from False
```

#### Inspect API Docs
Open `http://localhost:8000/docs` (Swagger UI) to test endpoints interactively.

#### Check Frontend Requests
Open browser DevTools (F12) → Network tab → See request/response bodies.

#### View Agent Logs
```bash
# Terminal with backend running
# Logs print to stdout/stderr
```

---

## Key Agno Framework Features Used

✅ **Multi-Tool Orchestration** - 2 tools (custom + DuckDuckGo) working together  
✅ **Structured Outputs** - Guaranteed `FloodRiskReport` schema  
✅ **System Instructions** - Step-by-step reasoning for deterministic behavior  
✅ **Error Handling** - Tool failures don't crash the agent; graceful degradation  
✅ **Tool Call Limits** - Prevents infinite loops with `tool_call_limit=8`  
✅ **LLM Flexibility** - Easily swap OpenAI for other providers (Claude, Anthropic, etc.)  

---

## Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'agno'`
```bash
pip install -r backend/requirements.txt
```

**Issue**: `OpenAI API key not found`
```bash
# Ensure .env file exists in backend/ with OPENAI_API_KEY
cat backend/.env  # Check it exists
```

**Issue**: `Agent execution failed`
- Check OpenAI API key validity
- Verify internet connection (tools need external APIs)
- Enable `debug_mode=True` in `agent.py` for detailed logs

### Frontend Issues

**Issue**: CORS errors in console
- Ensure backend is running on `http://localhost:8000`
- Check `FRONTEND_ORIGIN` in `backend/.env` matches frontend URL

**Issue**: API requests timeout
- Backend server may be slow; increase request timeout in `App.jsx`
- Check internet connection

### Tool Issues

**Issue**: DuckDuckGo search returns no results
- Normal behavior; agent continues with available data
- Try searching manually at duckduckgo.com to verify query works

**Issue**: Open-Meteo elevation returns null
- Try different coordinates
- Check your internet connection

---

## Performance & Scalability

### Current Implementation
- **Single agent** runs sequentially (Tool 1 → Tool 2 → Process)
- Typical response time: **3-8 seconds** (depends on OpenAI latency & search results)

### Optimization Ideas
1. **Caching**: Cache elevation & geocoding for frequently-requested areas
2. **Parallel Tool Calls**: Use Agno's parallel execution (if supported)
3. **Database**: Store historical reports for trend analysis
4. **Batch Processing**: Analyze multiple locations in one request
5. **Async Frontend**: Show loading spinner while agent processes

---

## License

This project is provided as-is for educational and demonstration purposes.

---

## References

- **Agno GitHub**: https://github.com/phidiax/agno
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **React Docs**: https://react.dev/
- **Vite Docs**: https://vitejs.dev/
- **Pydantic Docs**: https://docs.pydantic.dev/
- **OpenAI API**: https://platform.openai.com/docs/

---

## Support & Questions

For issues or questions about this project:
1. Check the **Troubleshooting** section above
2. Enable `debug_mode=True` in the agent for detailed logs
3. Review **API Reference** section for expected responses
4. Test endpoints using Swagger UI at `http://localhost:8000/docs`

---

**Built with ❤️ using Agno Agentic Framework**
