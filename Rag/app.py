
import streamlit as st
from simility_search_engine import search_hr_policy
from rag_chat import llm

# PAGE CONFIG
st.set_page_config(
    page_title="HR Policy AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# DARK PREMIUM CSS
st.markdown("""
<style>

.stApp {
    background: #0b1020;
    color: #e5e7eb;
}

header[data-testid="stHeader"] {
    background: #0b1020;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a32, #101326);
    border-right: 1px solid #293451;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

.main-title {
    background: linear-gradient(110deg, #182443, #30205c, #173b60);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #46517d;
    margin-bottom: 25px;
    box-shadow: 0 8px 35px rgba(75, 65, 180, 0.15);
}

.main-title h1 {
    color: #ffffff;
    font-size: 32px;
    margin: 0;
}

.main-title p {
    color: #c5c9e8;
    margin-top: 10px;
    font-size: 15px;
}

.welcome {
    background: linear-gradient(135deg, #151e38, #201b40);
    padding: 35px;
    border: 1px solid #39456d;
    border-radius: 20px;
    text-align: center;
    margin: 20px 0;
}

.welcome h2 {
    color: #ffffff;
}

.welcome p {
    color: #aab6d5;
}

div[data-testid="stChatMessage"] {
    background: #151d33;
    border: 1px solid #303c5b;
    border-radius: 16px;
    padding: 17px;
    margin-bottom: 14px;
}

div[data-testid="stChatMessage"] p {
    color: #e6eaf5;
}

div[data-testid="stChatInput"] {
    background: #151d33;
    border: 1px solid #53618e;
    border-radius: 15px;
}

div[data-testid="stChatInput"] textarea {
    color: white !important;
    background: transparent !important;
}

.stButton > button {
    background: #1a2541;
    color: #e6eaff;
    border: 1px solid #394b75;
    border-radius: 12px;
    padding: 12px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #34316b;
    color: white;
    border-color: #8b7cff;
}

div[data-testid="stExpander"] {
    background: #141c31;
    border: 1px solid #394665;
    border-radius: 12px;
}

div[data-testid="stMarkdownContainer"] {
    color: #e5e7eb;
}

hr {
    border-color: #34415f;
}

.footer {
    text-align: center;
    color: #7886a8;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "sessions" not in st.session_state:
    st.session_state.sessions = [
        {"title": "New Chat", "messages": []}
    ]

if "active_session" not in st.session_state:
    st.session_state.active_session = 0


# RAG FUNCTION
def generate_answer(question):

    try:
        results = search_hr_policy(question)

        if not results:
            return (
                "I could not find relevant information "
                "in the HR Policy document."
            ), []

        context_parts = []
        sources = []

        for result in results:

            payload = result.payload or {}
            content = payload.get("page_content", "")
            metadata = payload.get("metadata", {}) or {}

            if not content:
                continue

            page = metadata.get(
                "page",
                metadata.get("page_number", "Not available")
            )

            context_parts.append(
                f"Page: {page}\nContent: {content}"
            )

            if page not in sources:
                sources.append(page)

        if not context_parts:
            return "No relevant policy content found.", []

        context = "\n\n".join(context_parts)

        prompt = f"""
You are a professional HR Policy AI Assistant.

Answer the employee's question using ONLY the context below.

Rules:
1. Give clear and accurate answers.
2. Use simple professional English.
3. Do not invent HR policies.
4. Include important dates and numbers.
5. If information is unavailable, say so clearly.
6. Keep the answer easy to understand.

HR POLICY CONTEXT:
{context}

EMPLOYEE QUESTION:
{question}

ANSWER:
"""

        response = llm.invoke(prompt)
        answer = response.content

        if isinstance(answer, list):
            answer = "\n".join(
                item.get("text", "")
                for item in answer
                if isinstance(item, dict)
                and item.get("type") == "text"
            )

        answer = str(answer).strip()

        if not answer:
            return "AI returned an empty response. Please try again.", sources

        return answer, sources

    except Exception as e:
        return f"Error generating answer: {str(e)}", []


# SIDEBAR
with st.sidebar:

    st.markdown(
        "<h2>🤖 HR POLICY AI</h2>",
        unsafe_allow_html=True
    )

    st.caption("YOUR INTELLIGENT HR COMPANION")

    st.markdown("---")

    if st.button("＋  New Conversation", use_container_width=True):

        st.session_state.sessions.append({
            "title": "New Chat",
            "messages": []
        })

        st.session_state.active_session = (
            len(st.session_state.sessions) - 1
        )

        st.rerun()

    st.markdown("### 💬 Recent Conversations")

    for i, session in enumerate(st.session_state.sessions):

        if st.button(
            "💬 " + session["title"][:28],
            key=f"history_{i}",
            use_container_width=True
        ):
            st.session_state.active_session = i
            st.rerun()

    st.markdown("---")
    st.markdown("### ⚙️ Chat Settings")

    if st.button("🗑️ Clear Current Chat", use_container_width=True):

        current = st.session_state.active_session

        st.session_state.sessions[current]["messages"] = []
        st.session_state.sessions[current]["title"] = "New Chat"

        st.rerun()

    st.markdown("---")

    st.markdown("""
    <div style="color:#a5b4d4; font-size:13px; line-height:2;">
    <b>POWERED BY</b><br>
    ✦ Gemini AI<br>
    ✦ Qdrant Vector Database<br>
    ✦ Sentence Transformers<br>
    ✦ Streamlit
    </div>
    """, unsafe_allow_html=True)


# CURRENT SESSION
active = st.session_state.active_session
messages = st.session_state.sessions[active]["messages"]


# HEADER
st.markdown("""
<div class="main-title">

    <h1>✦ HR Policy Assistant</h1>

    <p>
    Intelligent HR Policy Search & AI-Powered Answers
    <br>
    Get instant answers from your organization's HR policy document.
    </p>

</div>
""", unsafe_allow_html=True)


# WELCOME SCREEN
if not messages:

    st.markdown("""
    <div class="welcome">

        <h2>👋 Welcome! How can I help you?</h2>

        <p>
        Ask me anything about employee leaves,
        benefits, attendance and HR policies.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ✨ Explore HR Policies")

    questions = [
        "How many annual leaves can an employee take?",
        "What is the maximum accumulation limit for Earned Leave?",
        "What are the maternity leave rules?",
        "What are the employee retirement rules?"
    ]

    for i, q in enumerate(questions):

        if st.button(
            "✦  " + q,
            key=f"question_{i}",
            use_container_width=True
        ):

            st.session_state.pending_question = q
            st.rerun()


# DISPLAY CHAT HISTORY
for msg in messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

        if msg["role"] == "assistant" and msg.get("sources"):

            with st.expander("📄 View PDF Sources"):

                for page in msg["sources"]:
                    st.write(f"HR Policy Document — Page {page}")


# CHAT INPUT
question = st.chat_input("Ask your HR policy question...")

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")


if question:

    messages.append({
        "role": "user",
        "content": question
    })

    if st.session_state.sessions[active]["title"] == "New Chat":
        st.session_state.sessions[active]["title"] = question[:28]

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("✦ Searching HR policies..."):

            answer, sources = generate_answer(question)

        st.markdown(answer)

        if sources:

            with st.expander("📄 View PDF Sources"):

                for page in sources:
                    st.write(f"HR Policy Document — Page {page}")

    messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })


# FOOTER
st.markdown("""
<div class="footer">
    HR POLICY AI | Intelligent Employee Support System
    <br>
    Powered by Retrieval-Augmented Generation (RAG)
</div>
""", unsafe_allow_html=True)
