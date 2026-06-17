Multi-Agent Startup Advisor (CrewAI + Gemini)
Project Overview

This project is a multi-agent AI system that simulates a startup consulting workflow. It takes a startup idea as input and generates a complete business report including market analysis, business strategy, financial projections, and investor pitch.

The system uses CrewAI to coordinate multiple LLM-based agents, each responsible for a specific part of the analysis.

Features
Multi-agent workflow using CrewAI
Market research generation
Business strategy creation
Financial analysis and projections
Investor pitch generation
Context-aware task chaining between agents
Architecture

User Input (Startup Idea)
→ Market Research Agent
→ Business Strategy Agent
→ Financial Analysis Agent
→ Investor Pitch Agent
→ Final Report Output

Each agent uses outputs from previous agents to generate more refined results.

Tech Stack
Python
CrewAI
Google Gemini API
LLM-based agent system
