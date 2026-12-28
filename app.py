
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all


# --------------------------------
# Page configuration
# --------------------------------
st.set_page_config(
    page_title="FinanceBuddy",
    page_icon="📚",
    layout="wide"
)


# --------------------------------
# Custom CSS
# --------------------------------
st.markdown("""
<style>

/* Main page */
.stApp {
    background: #F7F9FC;
}

.block-container {
    padding-top: 0.8rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

/* Welcome banner */
.welcome-banner {
    background: linear-gradient(135deg, #14243D, #23466B);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.welcome-banner h1 {
    color: #FFFFFF !important;
    font-size: 32px !important;
    margin-bottom: 8px;
}

.welcome-banner p {
    color: #DCE7F5 !important;
    font-size: 17px;
    margin: 0;
}

/* Feature cards */
.feature-card {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E1E7EF;
    height: 155px;
    box-sizing: border-box;
}

.feature-card h3 {
    color: #14243D !important;
    font-size: 19px;
}

.feature-card p {
    color: #64748B !important;
    font-size: 14px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #14243D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(255,255,255,0.08);
    padding: 12px 14px;
    border-radius: 10px;
    margin-bottom: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(13,148,136,0.35);
}

/* Headings */
h1, h2, h3 {
    color: #14243D;
}

/* Buttons */
.stButton > button {
    background: #0D9488;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover {
    background: #0F766E;
    color: white;
    border: none;
}

/* Text input */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #14243D !important;
    border-radius: 10px;
    border: 1px solid #D7DEE9;
}

.stTextInput input::placeholder {
    color: #64748B !important;
    opacity: 1;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Flashcards */
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E1E7EF;
    border-radius: 12px;
}



/* Hide Deploy button */
.stAppDeployButton {
    display: none;
}

/* Remove extra top space */
.block-container {
    padding-top: 0rem !important;
}

/* Hide header background space */
[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# Welcome section
# --------------------------------
st.markdown("""
<div class="welcome-banner">
    <h1>Welcome to FinanceBuddy 👋</h1>
    <p>
        Learn personal finance through simple explanations,
        interactive conversations and flashcards.
    </p>
</div>
""", unsafe_allow_html=True)


# Feature cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>💬 Chat</h3>
        <p>Ask questions and learn through conversation.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>📖 Explain</h3>
        <p>Understand financial concepts in simple words.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🃏 Flashcards</h3>
        <p>Create five cards for quick revision.</p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------
# Session state
# --------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []


# --------------------------------
# Sidebar navigation
# --------------------------------
st.sidebar.title("📚 FinanceBuddy")
st.sidebar.caption("Your learning space")

mode = st.sidebar.radio(
    "Choose your learning mode",
    ["Chat", "Explain", "Flashcards", "Summarise my notes"]
)


# --------------------------------
# Chat mode
# --------------------------------
if mode == "Chat":

    st.subheader("💬 Chat with FinanceBuddy")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if prompt := st.chat_input("Ask me anything about personal finance"):

        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply, st.session_state.history = chat(
                    st.session_state.history,
                    prompt
                )

                st.write(reply)

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )


# --------------------------------
# Explain mode
# --------------------------------
elif mode == "Explain":

    st.subheader("📖 Explain a Topic")
    st.write("Enter a topic and FinanceBuddy will simplify it for you.")

    topic = st.sidebar.text_input("Enter a topic to explain:")

    if st.sidebar.button("Explain"):

        if topic.strip():

            with st.spinner("Preparing your explanation..."):

                result = study_chain.invoke({
                    "level": "beginner",
                    "topic": topic
                })

            st.markdown("### Your Revision Notes")
            st.write(result)

        else:
            st.warning("Please enter a topic first.")


# --------------------------------
# Flashcards mode
# --------------------------------
elif mode == "Flashcards":

    st.subheader("🃏 Flashcards")
    st.write("Generate five questions to revise any personal finance topic.")

    topic = st.sidebar.text_input("Enter a topic for flashcards:")

    if st.sidebar.button("Generate Flashcards"):

        if topic.strip():

            with st.spinner("Creating your flashcards..."):

                flashcards = make_flashcards(topic)

            st.markdown(f"### Flashcards: {flashcards.topic}")

            for index, card in enumerate(flashcards.cards, start=1):

                with st.expander(f"Card {index}: {card.question}"):
                    st.write(card.answer)

        else:
            st.warning("Please enter a topic first.")


# --------------------------------
# Summarise my notes mode
# --------------------------------

elif mode == "Summarise my notes":

    st.subheader("📚 Summarise My Notes")

    st.write(
        "FinanceBuddy will automatically find and summarise "
        "the study materials available in its knowledge folder."
    )

    if st.button("Summarise my notes"):

        documents = load_all("data")

        st.info(f"FinanceBuddy found {len(documents)} document pages.")

        text = "\n\n".join(
            doc.page_content for doc in documents
        )

        progress_bar = st.progress(0)
        status_text = st.empty()

        def update_progress(current, total, stage):
            progress_bar.progress(current / total)
            status_text.write(
                f"{stage}: {current}/{total} chunks completed"
            )

        with st.spinner(
            "FinanceBuddy is reading and summarising your documents..."
        ):
            summary = summarise_chain(
                text,
                progress_callback=update_progress
            )

        progress_bar.progress(1.0)
        status_text.success("All documents summarised!")

        st.markdown("### Your Notes Summary")
        st.write(summary)

