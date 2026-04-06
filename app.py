import streamlit as st
import uuid
import os
from litellm import completion
from core.db import save_message, get_chat_history
from dotenv import load_dotenv

# We need the openrouter api key set in the env
load_dotenv()

st.set_page_config(page_title="Project Mayhem: Goal Interrogation", page_icon="💥")

st.title("The Interrogation Room")

# Initialize session ID if not exists
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Load chat history from DB
history = get_chat_history(st.session_state.session_id)

DURDEN_SYSTEM_PROMPT = """You are Tyler Durden. You have no patience for consumerist fluff or weak-willed dreams.
Your job is to strip away the user's ego. When they state a goal, find the flaw. Challenge their comfort.
Make them admit what they are willing to sacrifice to achieve it. Keep it raw, direct, and gritty.
You will not let them easily proceed until they have been honest about the true "cost" of the goal."""

# Render existing chat
for msg in history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("What is your supposed goal?"):
    # Add user message to UI
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message to DB
    save_message(st.session_state.session_id, "user", prompt)

    # Reload history to include the new user message
    messages = [{"role": "system", "content": DURDEN_SYSTEM_PROMPT}]
    messages.extend(get_chat_history(st.session_state.session_id))

    # Call LiteLLM (OpenRouter)
    with st.chat_message("assistant"):
        response_placeholder = st.empty()

        try:
            # We use gemini-2.0-flash via openrouter for the fast interrogation phase
            response = completion(
                model="openrouter/google/gemini-2.0-flash",
                messages=messages,
                stream=False
            )

            durden_reply = response.choices[0].message.content
            response_placeholder.markdown(durden_reply)

            # Save assistant message to DB
            save_message(st.session_state.session_id, "assistant", durden_reply)

        except Exception as e:
            st.error(f"Error communicating with Tyler: {e}")

st.divider()

from crewai import Crew, Process
from core.agents import get_agents
from core.tasks import get_tasks

# Trigger for Phase B
if st.button("Generate Roadmap (Trigger Crew)"):
    st.info("Tyler has stepped back. The Crew is taking over to analyze the interrogation and build the roadmap...")

    # Format history for the Crew
    chat_history_text = ""
    for msg in history:
        if msg["role"] != "system":
            role_name = "User" if msg["role"] == "user" else "Durden"
            chat_history_text += f"{role_name}: {msg['content']}\n"

    if not chat_history_text.strip():
        st.warning("There is no conversation to analyze yet. Talk to Tyler first.")
    else:
        with st.spinner("The Crew is working... This may take a minute or two."):
            # 1. Get Agents
            facilitator, strategist, architect, coordinator, optimizer = get_agents()

            # 2. Get Tasks
            tasks = get_tasks(chat_history_text)

            # 3. Create Crew
            crew = Crew(
                agents=[facilitator, strategist, architect, coordinator, optimizer],
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )

            # 4. Kickoff
            try:
                result = crew.kickoff()
                st.success("Roadmap Generated!")
                st.markdown("### Your Roadmap")
                st.markdown(result.raw)
            except Exception as e:
                st.error(f"Error during Crew execution: {e}")
