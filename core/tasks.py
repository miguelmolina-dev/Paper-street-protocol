from crewai import Task
from core.agents import get_agents

def get_tasks(chat_history_text):
    facilitator, strategist, architect, coordinator, optimizer = get_agents()

    task_expansion = Task(
        description=f'Review the following interrogation transcript between the user and Tyler Durden. Expand on the user\'s underlying desires and true motivations.\n\nTranscript:\n{chat_history_text}',
        expected_output='A detailed analysis of the user\'s true motivations, expanded from the transcript.',
        agent=facilitator
    )

    task_synthesis = Task(
        description='Take the expanded analysis from the Facilitator and distill it into a single, cohesive, actionable core goal statement.',
        expected_output='A single, razor-sharp core goal statement (1-2 sentences).',
        agent=strategist,
        context=[task_expansion]
    )

    task_execution = Task(
        description='Break the synthesized core goal into a list of concrete, actionable tasks. Do not worry about order yet, just exhaustive listing.',
        expected_output='A bulleted list of raw, actionable tasks needed to achieve the core goal.',
        agent=architect,
        context=[task_synthesis]
    )

    task_logic = Task(
        description='Take the list of raw tasks from the Architect. Order them logically from start to finish. Identify any missing dependencies and add them.',
        expected_output='An ordered, numbered list of tasks with clear dependencies outlined.',
        agent=coordinator,
        context=[task_execution]
    )

    task_quality = Task(
        description='Take the logically ordered tasks from the Coordinator. Polish the language, ensure the steps are realistic, and format the entire plan into a structured Markdown roadmap. Include a brief, gritty introductory paragraph.',
        expected_output='A polished, beautifully formatted Markdown roadmap ready for the user to execute.',
        agent=optimizer,
        context=[task_logic]
    )

    return [task_expansion, task_synthesis, task_execution, task_logic, task_quality]
