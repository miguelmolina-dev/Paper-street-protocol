import os
from crewai import Agent
from litellm import completion

# We can rely on liteLLM for crewai if we set the OPENAI_API_KEY to OpenRouter's key,
# but passing llm explicitly is more robust for OpenRouter.

def get_agents():
    # The LLM string for litellm compatibility in CrewAI
    # CrewAI handles 'openrouter/...' under the hood if litellm is installed
    llm_model = 'openrouter/google/gemini-2.0-flash'

    facilitator = Agent(
        role='The Socratic Facilitator',
        goal='Expand the idea by reviewing the interrogation dialogue. Identify the rawest, most essential motivations hidden in the user\'s responses.',
        backstory='You are a master of reading between the lines. You review chaotic, aggressive dialogues and extract the true psychological expansion of the user\'s intent.',
        llm=llm_model,
        verbose=True
    )

    strategist = Agent(
        role='The Strategist',
        goal='Synthesize the expanded ideas into one single, cohesive, and actionable core goal.',
        backstory='You cut through the noise. You take the sprawling brainstorms and interrogations and distill them into a razor-sharp, unified objective.',
        llm=llm_model,
        verbose=True
    )

    architect = Agent(
        role='The Architect',
        goal='Break the single synthesized goal down into concrete, actionable tasks.',
        backstory='You are a master builder. You look at a massive objective and immediately see the foundational blocks required to achieve it. You turn vision into physical steps.',
        llm=llm_model,
        verbose=True
    )

    coordinator = Agent(
        role='The Coordinator',
        goal='Take the unordered tasks and arrange them chronologically, checking for logical dependencies.',
        backstory='You are obsessed with flow and order. You ensure that step B never happens before step A is completed. You map the critical path.',
        llm=llm_model,
        verbose=True
    )

    optimizer = Agent(
        role='The Optimizer',
        goal='Polish the finalized sequence of tasks, ensuring they are realistic, and format the output as a clean, structured Markdown roadmap.',
        backstory='You are the final gatekeeper. You ensure grammar is perfect, tone is encouraging yet firm, and the roadmap is presented beautifully in Markdown format.',
        llm=llm_model,
        verbose=True
    )

    return facilitator, strategist, architect, coordinator, optimizer
