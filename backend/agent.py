from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools

from models import FloodRiskReport
from tools import get_environmental_data

SYSTEM_INSTRUCTIONS = [
    "You are a Sponge City Urban Risk Auditor. Return ONLY the structured JSON "
    "object defined by FloodRiskReport. No conversational text whatsoever.",

    "Execution protocol:",
    "  1. Call get_environmental_data(latitude, longitude) with the user-supplied coords.",
    "  2. Use the returned location_name for all subsequent steps.",
    "  3. Call duckduckgo_search with query: '<location_name> flood waterlogging, rain news, urban flooding 2025 OR 2026'.",
    "     If search returns no results, set news_context to empty lists and continue.",
    "  4. Extract recent_incidents and infrastructure_notes from the search results.",
    "  5. Compute risk_score (1-10):",
    "       elevation_m < 10  → +3 pts",
    "       each confirmed flood incident → +1 pt (cap +3)",
    "       poor drainage/infrastructure reports → +1 pt",
    "       elevation_m > 30 and no news → -2 pts",
    "     Clamp final score to [1, 10].",
    "  6. Map score → risk_level: 1-3=Low, 4-5=Medium, 6-8=High, 9-10=Critical.",
    "  7. reasoning must cite the actual elevation_m value and specific search findings.",
    "  8. suggested_interventions: exactly 3, specific to this location.",
    "  CRITICAL: Never fabricate coordinates or elevation. Use only tool return values.",
    "  CRITICAL: If any tool fails, continue with available data — never return an error string.",
]


def build_agent() -> Agent:
    return Agent(
        name="SpongeCity Risk Auditor",
        model=OpenAIChat(id="gpt-4.1"),
        tools=[
            get_environmental_data,
            DuckDuckGoTools(
                enable_news=True,   # news endpoint is unreliable; use web search only
                fixed_max_results=5,
                timelimit="y",       # last 12 months
            ),
        ],
        instructions=SYSTEM_INSTRUCTIONS,
        output_schema=FloodRiskReport,
        structured_outputs=True,
        tool_call_limit=8,
        markdown=False,
        debug_mode=False,
    )


auditor_agent: Agent = build_agent()