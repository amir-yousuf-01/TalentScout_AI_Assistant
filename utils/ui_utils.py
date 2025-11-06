import streamlit as st
from models.candidate import Candidate
from services.chat_service import ChatService
from typing import Dict, Any


def init_session_state():
    """
    Initialize all session state variables
    """
    # Chat service
    if 'chat_service' not in st.session_state:
        st.session_state.chat_service = ChatService()

    # Messages history
    if 'messages' not in st.session_state:
        st.session_state.messages = []

    # Conversation state
    if 'conversation_state' not in st.session_state:
        st.session_state.conversation_state = {
            "stage": "greeting",
            "missing_fields": [],
            "is_complete": False,
            "candidate_info": {}
        }

    # UI state
    if 'conversation_active' not in st.session_state:
        st.session_state.conversation_active = False


def render_sidebar(conversation_state: Dict[str, Any]):
    """
    Render the sidebar with candidate information and controls

    Args:
        conversation_state: Current conversation state from chat service
    """
    with st.sidebar:
        st.title("🤖 TalentScout")
        st.markdown("---")

        # Candidate Information Section
        st.header("Candidate Information")

        candidate_info = conversation_state.get("candidate_info", {})
        personal_info = candidate_info.get("personal_info", {})
        professional_info = candidate_info.get("professional_info", {})
        screening_data = candidate_info.get("screening_data", {})

        # Display collected information
        if personal_info.get("full_name"):
            st.subheader("👤 Personal Info")
            st.write(f"**Name:** {personal_info['full_name']}")
            if personal_info.get("email"):
                st.write(f"**Email:** {personal_info['email']}")
            if personal_info.get("phone"):
                st.write(f"**Phone:** {personal_info['phone']}")
            if personal_info.get("current_location"):
                st.write(f"**Location:** {personal_info['current_location']}")

        if professional_info.get("desired_position") or professional_info.get("years_experience"):
            st.subheader("💼 Professional Info")
            if professional_info.get("desired_position"):
                st.write(f"**Desired Position:** {professional_info['desired_position']}")
            if professional_info.get("years_experience"):
                st.write(f"**Experience:** {professional_info['years_experience']} years")

        if professional_info.get("tech_stack"):
            st.subheader("🛠️ Tech Stack")
            for tech in professional_info["tech_stack"]:
                st.write(f"• {tech.title()}")

        # Progress indicators
        st.markdown("---")
        st.header("Progress")

        # Stage indicator
        stage = conversation_state.get("stage", "greeting")
        stage_icons = {
            "greeting": "👋",
            "info_gathering": "📝",
            "tech_questions": "❓",
            "completion": "✅"
        }
        st.write(f"**Stage:** {stage_icons.get(stage, '📊')} {stage.replace('_', ' ').title()}")

        # Completion status
        is_complete = conversation_state.get("is_complete", False)
        if is_complete:
            st.success("✅ Profile Complete!")
        else:
            missing_count = len(conversation_state.get("missing_fields", []))
            st.info(f"📊 {missing_count} fields remaining")

        # Technical questions
        if screening_data.get("technical_questions"):
            st.subheader("📋 Technical Questions")
            for i, question in enumerate(screening_data["technical_questions"][:3], 1):
                st.write(f"{i}. {question}")
            if len(screening_data["technical_questions"]) > 3:
                st.caption(f"+ {len(screening_data['technical_questions']) - 3} more questions")

        # Controls
        st.markdown("---")
        st.header("Controls")

        if st.button("🔄 Reset Conversation", use_container_width=True):
            st.session_state.chat_service.reset_conversation()
            st.session_state.messages = []
            st.session_state.conversation_state = {
                "stage": "greeting",
                "missing_fields": [],
                "is_complete": False,
                "candidate_info": {}
            }
            st.rerun()

        if st.button("📊 Export Data", use_container_width=True):
            st.download_button(
                label="Download Candidate Data",
                data=str(candidate_info),
                file_name="candidate_data.json",
                mime="application/json"
            )


def render_chat_messages():
    """
    Render all chat messages from session state
    """
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def render_chat_input():
    """
    Render chat input and handle user messages
    """
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                chat_service = st.session_state.chat_service
                ai_response, conversation_state = chat_service.process_user_message(prompt)
                st.markdown(ai_response)

        # Update session state
        st.session_state.messages.append({"role": "assistant", "content": ai_response})
        st.session_state.conversation_state = conversation_state

        # Rerun to update UI
        st.rerun()


def render_welcome_screen():
    """
    Render the initial welcome screen
    """
    st.markdown("""
    # 🤖 Welcome to TalentScout AI Assistant!

    I'm here to help with your initial screening process. I'll:

    - 📝 Collect your basic information
    - 🛠️ Ask about your tech stack  
    - ❓ Generate relevant technical questions
    - ✅ Complete your initial screening

    **Ready to begin?** Just start typing below! 👇
    """)

    # Start conversation button
    if st.button("🎯 Start Screening", type="primary", use_container_width=True):
        st.session_state.conversation_active = True
        st.rerun()


def render_completion_screen():
    """
    Render the completion screen when screening is done
    """
    st.balloons()
    st.success("🎉 Screening Complete!")

    st.markdown("""
    ### Thank you for completing the initial screening!

    **Next Steps:**
    - Our team will review your information
    - You'll hear from us within 2-3 business days
    - Keep an eye on your email for updates

    You can export your data using the sidebar, or start a new conversation.
    """)

    if st.button("🔄 Start New Screening", type="primary", use_container_width=True):
        st.session_state.chat_service.reset_conversation()
        st.session_state.messages = []
        st.session_state.conversation_state = {
            "stage": "greeting",
            "missing_fields": [],
            "is_complete": False,
            "candidate_info": {}
        }
        st.session_state.conversation_active = False
        st.rerun()