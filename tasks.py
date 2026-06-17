from crewai import Task
from agents import (
    market_agent,
    strategy_agent,
    finance_agent,
    pitch_agent
)

def create_tasks(startup_idea):

    market_task = Task(
        description=f"""
        Analyze this startup idea:

        {startup_idea}

        Provide:
        - Market size (India/global)
        - Key competitors
        - Target customer segments
        """,
        expected_output="""
        A structured market research report with clear sections:
        1. Market Size
        2. Competitors
        3. Customer Segments
        """,
        agent=market_agent
    )

    strategy_task = Task(
        description="""
        Using the market research output,
        create a business strategy.

        Include:
        - Revenue model
        - Pricing strategy
        - Go-to-market plan
        """,
        expected_output="""
        A complete business strategy document with:
        1. Revenue model
        2. Pricing strategy
        3. Growth plan
        """,
        agent=strategy_agent,
        context=[market_task]
    )

    finance_task = Task(
        description="""
        Using market + strategy insights,
        create financial projections.

        Include:
        - 3-year revenue forecast
        - Cost structure
        - Break-even analysis
        """,
        expected_output="""
        Financial analysis report including:
        1. Revenue forecast
        2. Cost breakdown
        3. Break-even point
        """,
        agent=finance_agent,
        context=[market_task, strategy_task]
    )

    pitch_task = Task(
        description="""
        Using all previous outputs,
        create an investor-ready pitch.

        Include:
        - Problem
        - Solution
        - Market opportunity
        - Business model
        - Financial summary
        - Funding ask
        """,
        expected_output="""
        Investor pitch document with:
        1. Problem & Solution
        2. Market opportunity
        3. Business model
        4. Financial highlights
        5. Funding requirement
        """,
        agent=pitch_agent,
        context=[market_task, strategy_task, finance_task]
    )

    return [market_task, strategy_task, finance_task, pitch_task]