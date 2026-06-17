from crewai import Agent
from crewai.llm import LLM
import os
# 🔑 Use Gemini (replace with your real API key)
gemini_llm = LLM(
    model="gemini/gemini-1.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# ---------------------------
# 1. Market Research Agent
# ---------------------------
market_agent = Agent(
    role="Market Research Analyst",
    goal="Analyze startup idea and identify market opportunities",
    backstory="Expert in market sizing, competitor analysis, and customer segmentation",
    llm=gemini_llm,
    verbose=True
)

# ---------------------------
# 2. Strategy Agent
# ---------------------------
strategy_agent = Agent(
    role="Business Strategist",
    goal="Design business model and growth strategy",
    backstory="Experienced startup consultant specializing in revenue models and GTM strategies",
    llm=gemini_llm,
    verbose=True
)

# ---------------------------
# 3. Financial Agent
# ---------------------------
finance_agent = Agent(
    role="Financial Analyst",
    goal="Build financial projections and evaluate startup viability",
    backstory="Expert in startup finance, forecasting, and unit economics",
    llm=gemini_llm,
    verbose=True
)

# ---------------------------
# 4. Pitch Agent
# ---------------------------
pitch_agent = Agent(
    role="Investor Pitch Expert",
    goal="Create compelling investor-ready pitch decks",
    backstory="Venture capital pitch specialist with experience in fundraising storytelling",
    llm=gemini_llm,
    verbose=True
)