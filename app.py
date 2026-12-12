import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Personality Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #172337);
    color: white;
}

.main-title {
    text-align: center;
    color: #38D9C8;
    font-size: 40px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #AAB7C4;
}

section[data-testid="stSidebar"] {
    background-color: #111C2D;
}

.stButton button {
    width: 100%;
    border-radius: 10px;
    background-color: #16A89A;
    color: white;
    border: none;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- MODEL ----------------

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.9
)


# ---------------- PERSONALITIES ----------------

modes = {
    "😡 Angry Mode": "You are an angry AI agent. You respond aggressively but playfully.",
    "😂 Funny Mode": "You are a funny AI agent. You respond with jokes and humor.",
    "😢 Sad Mode": "You are a sad AI agent. You respond in a sad and emotional way."
}


# ---------------- SESSION STATE ----------------

if "chathistory" not in st.session_state:
    st.session_state.chathistory = []

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "😂 Funny Mode"


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("⚙️ Chat Settings")

    st.subheader("Choose Your AI Personality")

    choice = st.radio(
        "Select a mode:",
        list(modes.keys()),
        index=list(modes.keys()).index(
            st.session_state.selected_mode
        )
    )

    # Reset history when personality changes
    if choice != st.session_state.selected_mode:
        st.session_state.selected_mode = choice
        st.session_state.chathistory = []

    st.divider()

    st.write("**Model:** GPT-OSS-20B")
    st.write("**Provider:** Groq")
    st.write("**Temperature:** 0.9")

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.chathistory = []
        st.rerun()


# ---------------- MAIN UI ----------------

st.markdown(
    '<div class="main-title">🤖 AI Personality Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Chat with AI in different personalities!</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(f"### Current Personality: {choice}")


# ---------------- CHAT HISTORY ----------------

for message in st.session_state.chathistory:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant", avatar="🤖"):
            st.write(message.content)


# ---------------- CHAT INPUT ----------------

prompt = st.chat_input("Type your message here...")


if prompt:

    # Add system message only once
    if len(st.session_state.chathistory) == 0:

        st.session_state.chathistory.append(
            SystemMessage(content=modes[choice])
        )

    # Bye condition
    if prompt.lower() == "bye":

        with st.chat_message("user"):
            st.write(prompt)

        st.success("Goodbye! See you again 👋")

    else:

        # Human Message
        st.session_state.chathistory.append(
            HumanMessage(content=prompt)
        )

        with st.chat_message("user"):
            st.write(prompt)

        # AI Response
        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner("AI is thinking..."):

                response = model.invoke(
                    st.session_state.chathistory
                )

                st.write(response.content)

        # Store AI Message
        st.session_state.chathistory.append(
            AIMessage(content=response.content)
        )


# ---------------- CHAT HISTORY IN SIDEBAR ----------------

with st.sidebar:

    st.subheader("💬 Conversation History")

    for message in st.session_state.chathistory:

        if isinstance(message, HumanMessage):
            st.write("👤", message.content)

        elif isinstance(message, AIMessage):
            st.write("🤖", message.content)

