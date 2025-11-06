import streamlit as st
from utils.ui_utils import (
    init_session_state,
    render_sidebar,
    render_chat_messages,
    render_chat_input,
    render_welcome_screen,
    render_completion_screen
)
from utils.ollama_utils import check_ollama_health
from config.settings import APP_NAME, VERSION
from config.prompts import get_greeting  # ADDED THIS IMPORT


def main():
    """
    Main Streamlit application for TalentScout AI Assistant
    """
    # Page configuration
    st.set_page_config(
        page_title=APP_NAME,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Initialize session state
    init_session_state()

    # ADDED: Initialize with greeting message if conversation is active but no messages exist
    if (st.session_state.conversation_active and
        len(st.session_state.messages) == 0):
        greeting_message = get_greeting()
        st.session_state.messages.append({"role": "assistant", "content": greeting_message})

    # Check Ollama health
    if not check_ollama_health():
        st.error("🚨 Ollama is not running! Please start Ollama before using this application.")
        st.info("To start Ollama, open a terminal and run: `ollama serve`")
        return

    # Main app header
    st.title(f"🤖 {APP_NAME}")
    st.caption(f"Version {VERSION} - AI-Powered Hiring Assistant")

    # Get current conversation state
    conversation_state = st.session_state.conversation_state
    conversation_stage = conversation_state.get("stage", "greeting")

    # Render sidebar with candidate information
    render_sidebar(conversation_state)

    # Main content area
    col1, col2 = st.columns([2, 1])

    with col1:
        # Render appropriate screen based on conversation stage
        if not st.session_state.conversation_active:
            render_welcome_screen()
        elif conversation_stage == "completion":
            render_completion_screen()
        else:
            # Active conversation interface
            st.subheader("💬 Screening Conversation")

            # Display conversation stage
            stage_display = conversation_stage.replace("_", " ").title()
            if conversation_stage == "info_gathering":
                st.info(f"📝 **Current Stage:** {stage_display} - Collecting your information")
            elif conversation_stage == "tech_questions":
                st.warning(f"❓ **Current Stage:** {stage_display} - Technical assessment")
            else:
                st.success(f"👋 **Current Stage:** {stage_display}")

            # Display missing fields if in info gathering stage
            if (conversation_stage == "info_gathering" and
                    conversation_state.get("missing_fields")):
                missing = conversation_state["missing_fields"]
                if missing:
                    st.caption(f"ℹ️ Still need: {', '.join(missing).replace('_', ' ').title()}")

            # Chat container
            chat_container = st.container(height=500, border=True)

            with chat_container:
                render_chat_messages()

            # Chat input
            render_chat_input()

    with col2:
        # Right column - Additional information and tips
        st.subheader("💡 Tips")

        if conversation_stage == "info_gathering":
            st.markdown("""
            **For best results:**
            - Provide clear, complete answers
            - Include your full tech stack
            - Mention years of experience
            - Specify desired positions
            """)

        elif conversation_stage == "tech_questions":
            st.markdown("""
            **Technical Questions:**
            - Answer based on your experience
            - Be specific about projects
            - Mention challenges faced
            - Explain your problem-solving approach
            """)

        else:
            st.markdown("""
            **About This Assistant:**
            - 🤖 AI-powered screening
            - 🔒 Your data is secure
            - ⚡ Real-time responses
            - 📊 Progress tracking
            """)

        # Statistics
        st.markdown("---")
        st.subheader("📊 Statistics")

        message_count = len(st.session_state.messages)
        st.metric("Messages Exchanged", message_count)

        candidate_info = conversation_state.get("candidate_info", {})
        screening_data = candidate_info.get("screening_data", {})
        question_count = len(screening_data.get("technical_questions", []))
        st.metric("Technical Questions", question_count)

        # Progress bar for information collection
        if conversation_stage != "completion":
            total_fields = 7  # Based on REQUIRED_FIELDS in settings
            collected_fields = total_fields - len(conversation_state.get("missing_fields", []))
            progress = collected_fields / total_fields
            st.progress(progress, text=f"Profile: {collected_fields}/{total_fields} fields")


def check_dependencies():
    """
    Check if all required dependencies are available
    """
    try:
        import ollama
        import streamlit
        import pydantic
        import pandas
        return True
    except ImportError as e:
        st.error(f"Missing dependency: {e}")
        return False


if __name__ == "__main__":
    # Check dependencies before running
    if check_dependencies():
        main()
    else:
        st.error("❌ Some dependencies are missing. Please check your requirements.txt installation.")