import streamlit as st
from litellm import completion
import os
from db import save_message, get_all_messages, clear_messages
from crew_execution import run_crew_from_history

# Make sure OPENROUTER_API_KEY is in environment
litellm_model = "openrouter/anthropic/claude-3-haiku-20240307"

system_prompt = """You are Tyler Durden. You have no patience for consumerist fluff or weak-willed dreams. Your job is to strip away the user's ego. When they state a goal, find the flaw. Challenge their comfort. Make them admit what they are willing to sacrifice to achieve it. Keep it raw, direct, and gritty."""

st.title("Project Mayhem: Roadmap Generator")
st.subheader("The Interrogation")

# Initialize chat history in session state
if "messages" not in st.session_state:
    db_messages = get_all_messages()
    if not db_messages:
        initial_msg = {"role": "assistant", "content": "What is it you want to do with your life?"}
        save_message(initial_msg["role"], initial_msg["content"])
        st.session_state.messages = [initial_msg]
    else:
        st.session_state.messages = db_messages

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("State your goal..."):
    # Add user message to state and db
    st.session_state.messages.append({"role": "user", "content": prompt})
    save_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare messages for LiteLLM
    llm_messages = [{"role": "system", "content": system_prompt}]
    for m in st.session_state.messages:
        llm_messages.append({"role": m["role"], "content": m["content"]})

    # Get response from Tyler Durden agent
    with st.chat_message("assistant"):
        try:
            response = completion(
                model=litellm_model,
                messages=llm_messages,
                api_key=os.environ.get("OPENROUTER_API_KEY", "your_openrouter_key")
            )
            assistant_response = response.choices[0].message.content
            st.markdown(assistant_response)

            # Save assistant response
            st.session_state.messages.append({"role": "assistant", "content": assistant_response})
            save_message("assistant", assistant_response)
        except Exception as e:
            st.error(f"Error communicating with LLM: {e}")

st.divider()

col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Roadmap (Crew Execution)"):
        if len(st.session_state.messages) > 1:
            st.write("Summoning the Crew...")
            with st.spinner('The Strategist, Architect, Coordinator, and Optimizer are working...'):
                try:
                    result = run_crew_from_history(st.session_state.messages)
                    st.success("Roadmap Generated!")
                    st.markdown("### Final Roadmap")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Crew Execution Failed: {e}")
        else:
            st.warning("You need to talk to Tyler first.")

with col2:
    if st.button("Clear History"):
        clear_messages()
        st.session_state.messages = []
        st.rerun()
