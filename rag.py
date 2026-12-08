
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nova AI - RAG Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. LOAD API KEY
# ==========================================

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

# ==========================================
# 3. CUSTOM PROFESSIONAL UI
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #0b1120;
    color: #f8fafc;
}

/* Main content */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 130px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

/* Headings */
h1, h2, h3 {
    color: #ffffff !important;
}

/* Normal text */
p, label, span {
    color: #e5e7eb;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #172235;
    border: 1px solid #263449;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* User input container */
[data-testid="stChatInput"] {
    background: #172235 !important;
    border: 1px solid #475569 !important;
    border-radius: 14px !important;
}

/* Input text - important visibility fix */
[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #38bdf8 !important;
    background: transparent !important;
    font-size: 16px !important;
}

/* Input placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #94a3b8 !important;
    -webkit-text-fill-color: #94a3b8 !important;
    opacity: 1 !important;
}

/* Other text areas */
.stTextArea textarea {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
}

/* Buttons hover */
.stButton > button:hover {
    border: 1px solid #38bdf8;
    color: white !important;
}

/* Header */
.hero {
    background: linear-gradient(120deg, #172554, #312e81);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #3730a3;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #cbd5e1;
    font-size: 15px;
}

/* Information cards */
.info-card {
    background: #172235;
    border: 1px solid #263449;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 12px;
}

/* Small labels */
.small-text {
    color: #94a3b8;
    font-size: 13px;
}

/* Success */
.success-text {
    color: #4ade80;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. KNOWLEDGE BASE
# ==========================================

document = [
    c:\Users\sa\Downloads\Assignment-1 Cyber Security (DI-325).pdf]

# ==========================================
# 5. TF-IDF VECTOR DATABASE
# ==========================================

@st.cache_resource
def create_vector_database():
    vectorizer = TfidfVectorizer()
    doc_vectors = vectorizer.fit_transform(documents)
    return vectorizer, doc_vectors

vectorizer, doc_vectors = create_vector_database()


# ==========================================
# 6. RETRIEVAL FUNCTION
# ==========================================

def retrieve(question, top_k=2):

    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector,
        doc_vectors
    )[0]

    best_indexes = scores.argsort()[::-1][:top_k]

    results = []

    for i in best_indexes:
        results.append({
            "document": documents[i],
            "score": round(float(scores[i]), 3)
        })

    return results


# ==========================================
# 7. GROQ AI FUNCTION
# ==========================================

def ask_llm(question, context_docs):

    context = "\n".join(
        "- " + item["document"]
        for item in context_docs
    )

    prompt = f"""
You are a helpful College AI Assistant.

Answer the question using ONLY the information
provided in the context.

If the answer is not available in the context,
say exactly:

"I don't know based on the given information."

Do not invent facts.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content


# ==========================================
# 8. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "retrieved_data" not in st.session_state:
    st.session_state.retrieved_data = {}


# ==========================================
# 9. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🤖 NOVA AI")

    st.caption("Retrieval Augmented Generation")

    st.divider()

    st.markdown("### ⚙️ System Information")

    st.success("Knowledge Base Loaded")

    st.info(f"Total Documents: {len(documents)}")

    st.info("Retrieval: TF-IDF")

    st.info("Similarity: Cosine Similarity")

    st.info("AI Model: Groq GPT-OSS-20B")

    st.divider()

    st.markdown("### 📚 RAG Process")

    st.markdown("""
    **1. Retrieve**

    Find relevant documents.

    **2. Augment**

    Add context to the prompt.

    **3. Generate**

    Generate an AI answer.
    """)

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.retrieved_data = {}
        st.rerun()

    st.caption("Nova AI RAG Assistant | Streamlit")


# ==========================================
# 10. MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">

    <h1>🤖 NOVA AI RAG ASSISTANT</h1>

    <p>
    Intelligent Knowledge-Based Chatbot
    <br>
    Ask questions and get answers from your college knowledge base.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# 11. API VALIDATION
# ==========================================

if not API_KEY:

    st.error(
        "Groq API key not found. Please add GROQ_API_KEY "
        "to your .env file."
    )

    st.code("GROQ_API_KEY=your_api_key_here")

    st.stop()

try:
    client = Groq(api_key=API_KEY)

except Exception as e:
    st.error(f"API initialization error: {e}")
    st.stop()


# ==========================================
# 12. WELCOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("### 👋 Welcome to Nova AI")

    st.write(
        "Ask anything about college facilities, "
        "exams, scholarships, library and attendance."
    )

    st.markdown("### 💡 Try these questions")

    example_questions = [
        "What are the library opening hours?",
        "How many books can students borrow?",
        "What is the late fee?",
        "When do final exams start?",
        "What are the scholarship requirements?",
        "What is the attendance requirement?"
    ]

    for question in example_questions:

        if st.button(
            "💬 " + question,
            key="example_" + question,
            use_container_width=True
        ):

            st.session_state.pending_question = question
            st.rerun()


# ==========================================
# 13. DISPLAY CHAT HISTORY
# ==========================================

for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            retrieved = st.session_state.retrieved_data.get(index)

            if retrieved:

                with st.expander("📚 View Retrieved Documents"):

                    for item in retrieved:

                        st.markdown(
                            f"**Similarity Score: {item['score']}**"
                        )

                        st.write(item["document"])

                        st.divider()


# ==========================================
# 14. CHAT INPUT
# ==========================================

question = st.chat_input(
    "Type your question here..."
)

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")


# ==========================================
# 15. PROCESS QUESTION
# ==========================================

if question:

    question = question.strip()

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner("🔍 Searching knowledge base..."):

            retrieved = retrieve(question)

        with st.spinner("🤖 Nova AI is generating your answer..."):

            try:

                answer = ask_llm(question, retrieved)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                assistant_index = len(st.session_state.messages) - 1

                st.session_state.retrieved_data[assistant_index] = retrieved

            except Exception as e:

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Sorry, an error occurred: {str(e)}"
                })

        st.rerun()


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<p style='text-align:center;color:#64748b;'>"
    "Powered by Groq AI | TF-IDF | Cosine Similarity | Streamlit"
    "</p>",
    unsafe_allow_html=True
)
