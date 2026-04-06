# Project Mayhem: Goal Interrogation & Roadmap Generation

This is a multi-agent system built with Streamlit, CrewAI, LiteLLM, and SQLite. It utilizes models via OpenRouter.

## Phase A: The Interrogation
You chat with a "Tyler Durden" persona who challenges your goals. The chat history is saved to a local SQLite database.

## Phase B: The Crew
When you are ready, you can trigger the Crew to analyze the chat history. The process uses a funnel approach with 5 agents:
- **Expansion:** The Socratic Facilitator
- **Synthesis:** The Strategist
- **Execution:** The Architect
- **Logic:** The Coordinator
- **Quality:** The Optimizer

## Setup
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the root directory and add your OpenRouter API key:
   ```
   OPENROUTER_API_KEY="your_api_key_here"
   ```
3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
