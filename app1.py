from crewai import Crew
from tasks import create_tasks
from agents import market_agent, strategy_agent, finance_agent, pitch_agent


def run_startup_advisor(user_input):

    crew = Crew(
        agents=[market_agent, strategy_agent, finance_agent, pitch_agent],
        tasks=create_tasks(user_input),
        verbose=True
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    idea = input("Enter your startup idea: ")
    output = run_startup_advisor(idea)

    print("\n===== FINAL STARTUP REPORT =====\n")
    print(output)