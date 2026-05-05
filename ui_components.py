import streamlit as st

def render_header():
    """Renders the main application header."""
    st.markdown("<h1 style='text-align: center; color: #1E88E5;'>🏏 Cric Intelligence</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2em;'>Your AI Agent for Cricket Stats, Math, and Fact Checking</p>", unsafe_allow_html=True)
    st.divider()

def render_chat_message(role: str, content: str):
    """Renders a chat message with an avatar."""
    with st.chat_message(role):
        st.write(content)

def render_sidebar_config() -> str:
    """Renders the sidebar configuration and returns the selected model."""
    st.sidebar.header("⚙️ Configuration")
    
    selected_model = st.sidebar.selectbox(
        "Select LLM Model",
        ("gemini-2.5-flash", "gemini-2.5-pro", "gemini-3.0-flash"),
        index=0
    )
    
    st.sidebar.divider()
    st.sidebar.info("The agent will automatically wait 15 seconds before calling the LLM to prevent rate limits.")
    return selected_model

def render_download_logs(log_file_path: str):
    """Renders the download button for logs."""
    st.sidebar.header("📝 Telemetry & Logs")
    st.sidebar.write("Download the execution logs containing all tool calls, connections, and timestamps.")
    
    try:
        with open(log_file_path, "r", encoding="utf-8") as f:
            log_data = f.read()
            st.sidebar.download_button(
                label="📥 Download Logs",
                data=log_data,
                file_name="cric_intelligence.log",
                mime="text/plain"
            )
    except FileNotFoundError:
        st.sidebar.warning("No logs found yet. Start chatting to generate logs.")
