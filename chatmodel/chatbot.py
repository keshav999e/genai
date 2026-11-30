
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()

# Streamlit Page Configuration
st.set_page_config(
    page_title="Keshav AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize Model
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="you are a funny AI agents")
    ]

# UI Heading
st.title("🤖 Keshav AI Chatbot")
st.caption("Powered by LangChain + Groq")

st.divider()

# Display Previous Messages
for message in st.session_state.messages[1:]:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# User Input
prompt = st.chat_input("Type your message here...")

if prompt:

    # Display User Message
    with st.chat_message("user"):
        st.write(prompt)

    # Add Human Message to History
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    # Generate AI Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = model.invoke(
                st.session_state.messages
            )

            st.write(response.content)

    # Add AI Message to History
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )
