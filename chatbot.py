
import os
import streamlit as st
from groq import Groq
import chat_manager

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nova AI - ChatGPT",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. LIGHT PROFESSIONAL UI
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F3F4FA;
    color: #292D3B;
}

/* Main content */
.main .block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E5E7EF;
}

section[data-testid="stSidebar"] * {
    color: #292D3B;
}

/* Headings */
h1, h2, h3 {
    color: #292D3B !important;
}

/* Paragraphs and normal text */
p, label, span {
    color: #292D3B;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E6E8F0;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 14px;
    box-shadow: 0 2px 8px rgba(30, 35, 60, 0.04);
}

/* Chat message text */
[data-testid="stChatMessage"] p {
    color: #292D3B !important;
    line-height: 1.7;
}

/* Chat input container */
[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #D9DCE8 !important;
    border-radius: 16px !important;
    box-shadow: 0 3px 12px rgba(30, 35, 60, 0.06);
}

/* Chat input typing area */
[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #202436 !important;
    -webkit-text-fill-color: #202436 !important;
    caret-color: #7166D9 !important;
    font-size: 16px !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #85899A !important;
    -webkit-text-fill-color: #85899A !important;
    opacity: 1 !important;
}

/* Other text areas and input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF !important;
    color: #292D3B !important;
    border-radius: 10px !important;
}

/* Buttons */
.stButton > button {
    background: #7166D9;
    color: #FFFFFF !important;
    border: none;
    border-radius: 10px;
    padding: 9px 16px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #5E52C5;
    color: #FFFFFF !important;
    border: none;
}

/* Sidebar buttons */
section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
}

/* Select boxes */
[data-baseweb="select"] {
    background: #FFFFFF !important;
}

/* Dividers */
hr {
    border-color: #E5E7EF !important;
}

/* Chat title */
.nova-title {
    font-size: 34px;
    font-weight: 750;
    color: #5145B8;
    margin-bottom: 4px;
}

.nova-subtitle {
    color: #777D91;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Welcome card */
.welcome-card {
    background: #FFFFFF;
    border: 1px solid #E5E7EF;
    border-radius: 18px;
    padding: 28px;
    margin-top: 20px;
    margin-bottom: 25px;
    box-shadow: 0 3px 12px rgba(30, 35, 60, 0.04);
}

.welcome-card h3 {
    color: #5145B8 !important;
    margin-top: 0;
}

.welcome-card p {
    color: #62697C !important;
    margin-bottom: 0;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. GROQ API CONFIGURATION
# ==========================================

api_key = os.getenv("GROQ_API_KEY")

try:
    if not api_key:
        api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    pass

if not api_key:
    st.error("Groq API key not found. Please add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# ==========================================
# 4. AI PERSONALITIES
# ==========================================

PERSONAS = {
    "General Assistant":
        "You are Nova AI, a helpful and friendly AI assistant. "
        "Give accurate, clear and useful answers.",

    "Programming Assistant":
        "You are an expert programming assistant. "
        "Explain programming concepts in simple language. "
        "Provide correct code examples and step-by-step guidance.",

    "Writing Assistant":
        "You are a professional writing assistant. "
        "Help users write, improve, summarize and correct text.",

    "Short Answers":
        "You are Nova AI. Give short, direct and easy-to-understand answers."
}

# ==========================================
# 5. SESSION STATE
# ==========================================

if "all_sessions" not in st.session_state:
    st.session_state.all_sessions = chat_manager.load_all_sessions() or {}

if "current_session_id" not in st.session_state:
    st.session_state.current_session_id = None

if "selected_model" not in st.session_state:
    st.session_state.selected_model = "openai/gpt-oss-120b"

if "selected_persona" not in st.session_state:
    st.session_state.selected_persona = "General Assistant"

if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7

# ==========================================
# 6. CHAT SESSION FUNCTIONS
# ==========================================

def refresh_sessions():
    st.session_state.all_sessions = chat_manager.load_all_sessions() or {}


def new_chat():
    session_id = chat_manager.create_new_session()
    refresh_sessions()
    st.session_state.current_session_id = session_id
    st.rerun()


def get_current_session():
    session_id = st.session_state.current_session_id

    if not session_id:
        return None

    return chat_manager.get_session(session_id)


def make_new_chat_if_needed():
    if not st.session_state.current_session_id:
        new_chat()


# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#5145B8;'>🤖 Nova AI</h2>",
        unsafe_allow_html=True
    )

    st.caption("Your intelligent AI assistant")

    st.divider()

    if st.button("＋  New Chat", use_container_width=True):
        new_chat()

    st.markdown("### Chat History")

    refresh_sessions()

    sessions = st.session_state.all_sessions

    if sessions:
        for session_id, session_data in reversed(list(sessions.items())):

            title = session_data.get("title", "New Chat")

            col1, col2 = st.columns([5, 1])

            with col1:
                if st.button(
                    f"💬 {title[:25]}",
                    key=f"open_{session_id}",
                    use_container_width=True
                ):
                    st.session_state.current_session_id = session_id
                    st.rerun()

            with col2:
                with st.popover("⋮"):
                    new_title = st.text_input(
                        "Chat title",
                        value=title,
                        key=f"title_{session_id}"
                    )

                    if st.button(
                        "Rename",
                        key=f"rename_{session_id}",
                        use_container_width=True
                    ):
                        chat_manager.rename_session(session_id, new_title)
                        refresh_sessions()
                        st.rerun()

                    if st.button(
                        "Delete",
                        key=f"delete_{session_id}",
                        use_container_width=True
                    ):
                        chat_manager.delete_session(session_id)

                        if st.session_state.current_session_id == session_id:
                            st.session_state.current_session_id = None

                        refresh_sessions()
                        st.rerun()
    else:
        st.caption("Your conversations will appear here.")

    st.divider()

    st.markdown("### ⚙️ Preferences")

    model_options = [
        "openai/gpt-oss-120b",
        "llama-3.3-70b-versatile"
    ]

    st.session_state.selected_model = st.selectbox(
        "AI Model",
        model_options,
        index=model_options.index(st.session_state.selected_model)
        if st.session_state.selected_model in model_options else 0
    )

    persona_options = list(PERSONAS.keys())

    st.session_state.selected_persona = st.selectbox(
        "AI Personality",
        persona_options,
        index=persona_options.index(st.session_state.selected_persona)
    )

    st.session_state.temperature = st.slider(
        "Creativity",
        min_value=0.0,
        max_value=1.0,
        value=float(st.session_state.temperature),
        step=0.1
    )

    st.divider()

    st.caption("Nova AI | Powered by Groq")

# ==========================================
# 8. MAIN CHAT AREA
# ==========================================

st.markdown(
    '<div class="nova-title">🤖 Nova AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="nova-subtitle">'
    'Your personal AI assistant — ask anything and get intelligent answers.'
    '</div>',
    unsafe_allow_html=True
)

current_session = get_current_session()

# Welcome screen
if not current_session:

    st.markdown("""
    <div class="welcome-card">
        <h3>Welcome to Nova AI 👋</h3>
        <p>
            I am ready to help you with programming, studies,
            writing, ideas and everyday questions.
            Type a message below to start a conversation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### What can I help you with?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("📚 **Study Assistance**")
        st.caption("Understand difficult topics in simple words.")

        st.markdown("💻 **Programming Help**")
        st.caption("Learn Python, Java, HTML, CSS and more.")

    with col2:
        st.markdown("✍️ **Writing Support**")
        st.caption("Write, improve and summarize content.")

        st.markdown("💡 **Creative Ideas**")
        st.caption("Explore ideas and solve problems.")

# Display conversation
else:

    messages = current_session.get("messages", [])

    for message in messages:

        role = message.get("role", "assistant")
        content = message.get("content", "")

        if role in ["user", "assistant"]:
            with st.chat_message(role):
                st.markdown(content)

# ==========================================
# 9. CHAT INPUT AND AI RESPONSE
# ==========================================

user_prompt = st.chat_input("Message Nova AI...")

if user_prompt:

    # Create a chat session if required
    if not st.session_state.current_session_id:
        new_session_id = chat_manager.create_new_session()
        st.session_state.current_session_id = new_session_id
        refresh_sessions()

    session_id = st.session_state.current_session_id

    # Get current chat
    current_session = chat_manager.get_session(session_id)

    if current_session is None:
        st.error("Could not load this conversation. Please start a new chat.")
        st.stop()

    messages = current_session.get("messages", [])

    # Save and display user message
    messages.append({
        "role": "user",
        "content": user_prompt
    })

    current_session["messages"] = messages

    # Automatically create chat title
    if len(messages) == 1:
        try:
            title = chat_manager.auto_title_from_prompt(user_prompt)
            if title:
                chat_manager.rename_session(session_id, title)
        except Exception:
            pass

    chat_manager.save_session(session_id, current_session)

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Prepare AI instructions
    system_prompt = PERSONAS[st.session_state.selected_persona]

    groq_messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Include conversation history
    for message in messages:
        if message.get("role") in ["user", "assistant"]:
            groq_messages.append({
                "role": message["role"],
                "content": message["content"]
            })

    # Generate AI response
    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        full_response = ""

        try:
            stream = client.chat.completions.create(
                model=st.session_state.selected_model,
                messages=groq_messages,
                temperature=st.session_state.temperature,
                max_completion_tokens=2048,
                stream=True
            )

            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    full_response += chunk.choices[0].delta.content
                    response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)

        except Exception as error:
            full_response = (
                "Sorry, I could not generate a response. "
                f"Please check your API key, model or internet connection.\n\n"
                f"Error: {error}"
            )
            response_placeholder.error(full_response)

    # Save assistant response
    messages.append({
        "role": "assistant",
        "content": full_response
    })

    current_session["messages"] = messages

    chat_manager.save_session(session_id, current_session)
    refresh_sessions()
