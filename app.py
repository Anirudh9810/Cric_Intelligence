import streamlit as st
import asyncio
from ui_components import render_header, render_chat_message, render_sidebar_config, render_download_logs
from agent_client import ask_agent
from logger_utils import get_log_file_path, log_event

st.set_page_config(page_title="Cric Intelligence", page_icon="🏏", layout="centered")

def main():
    # Render UI Prefabs
    render_header()
    
    # Get model from sidebar prefab
    selected_model = render_sidebar_config()
    
    # Render logs download prefab
    render_download_logs(get_log_file_path())

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        render_chat_message(message["role"], message["content"])

    # React to user input
    if prompt := st.chat_input("Ask about cricket stats, do math, or upload a file for fact-checking..."):
        # Display user message in chat message container
        render_chat_message("user", prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Agent is thinking (Note: 15s LLM throttle is active)..."):
                log_event(f"User Prompt: {prompt}")
                # Call agent async logic
                response = asyncio.run(ask_agent(prompt, selected_model))
                st.write(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

        # Refresh sidebar to update logs after execution
        st.rerun()

if __name__ == "__main__":
    main()
