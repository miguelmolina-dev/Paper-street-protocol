import os
from crewai import Agent, Task, Crew, Process

# Using environment variables so it uses the litellm convention.
# Make sure to set OPENROUTER_API_KEY appropriately before running.
os.environ["LITELLM_API_KEY"] = os.environ.get("OPENROUTER_API_KEY", "your_openrouter_key")
default_llm = "openrouter/anthropic/claude-3-haiku-20240307" # Can change depending on user requirements

# Note: In crewai v0.34.0+ you can pass `llm` directly as a string or a litellm wrapper.

def get_crew(chat_history_str):
    # Agent 1: Synthesis
    strategist = Agent(
        role='The Strategist',
        goal='Listen to the entire dialogue and extract the core goal.',
        backstory='You are a master strategist. You cut through the noise and identify the singular, most important objective hidden within the chaotic exchange.',
        verbose=True,
        llm=default_llm,
        allow_delegation=False
    )

    # Agent 2: Execution
    architect = Agent(
        role='The Architect',
        goal='Break the synthesized goal into actionable tasks.',
        backstory='You build systems. You take abstract goals and deconstruct them into practical, sequential steps.',
        verbose=True,
        llm=default_llm,
        allow_delegation=False
    )

    # Agent 3: Logic
    coordinator = Agent(
        role='The Coordinator',
        goal='Order the tasks, check dependencies, and eliminate redundancies.',
        backstory='You are the logistical mastermind. You ensure that steps happen in the correct order and nothing is wasted.',
        verbose=True,
        llm=default_llm,
        allow_delegation=False
    )

    # Agent 4: Quality
    optimizer = Agent(
        role='The Optimizer',
        goal='Polish the grammar, ensure steps are realistic, and format everything into a structured Markdown file.',
        backstory='You are the final gatekeeper. You refine the output so it is clear, professional, and ready for immediate implementation.',
        verbose=True,
        llm=default_llm,
        allow_delegation=False
    )


    # Tasks
    synthesis_task = Task(
        description=f'Analyze the following dialogue history and extract the core, fundamental goal of the user.\n\nDialogue History:\n{chat_history_str}\n\nWhat is the true objective?',
        expected_output='A clear, concise paragraph stating the user\'s ultimate goal based on the dialogue.',
        agent=strategist
    )

    execution_task = Task(
        description='Take the synthesized core goal and break it down into a list of specific, actionable tasks necessary to achieve it.',
        expected_output='An unordered list of necessary tasks to achieve the core goal.',
        agent=architect
    )

    logic_task = Task(
        description='Take the list of tasks and order them logically. Identify any dependencies between tasks and ensure the sequence makes sense from start to finish.',
        expected_output='A logically ordered, numbered list of tasks with clear dependencies noted.',
        agent=coordinator
    )

    quality_task = Task(
        description='Take the logically ordered tasks and polish the language. Ensure the roadmap is highly professional, realistic, and formatted strictly as a comprehensive Markdown file.',
        expected_output='A structured Markdown document containing the finalized roadmap.',
        agent=optimizer,
        output_file='roadmap.md'
    )

    crew = Crew(
        agents=[strategist, architect, coordinator, optimizer],
        tasks=[synthesis_task, execution_task, logic_task, quality_task],
        process=Process.sequential,
        verbose=True
    )

    return crew

def run_crew_from_history(messages):
    history_str = "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in messages])

    crew = get_crew(history_str)
    result = crew.kickoff()
    return result

if __name__ == "__main__":
    # Test execution
    dummy_history = [
        {"role": "user", "content": "I want to build a rocket ship."},
        {"role": "assistant", "content": "Why? It's expensive and dangerous. What are you sacrificing?"},
        {"role": "user", "content": "I don't care about the cost. I want to leave earth."}
    ]
    res = run_crew_from_history(dummy_history)
    print("Crew Output:")
    print(res)
