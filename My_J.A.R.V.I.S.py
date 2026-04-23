import streamlit as st
from dotenv import load_dotenv
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

# Load env
load_dotenv()

# LLM setup
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are J.A.R.V.I.S, a smart AI assistant. You have to generate the text in bullet points briefly and concisely. Generate some necessary and crucial information related to the query asked."),
    ("human", "Question: {question}")
])

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# Page config
st.set_page_config(page_title="JARVIS AI", page_icon="🤖", layout="centered")

# Title
st.title("🤖 J.A.R.V.I.S: My AI Assistant")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box (modern)
user_input = st.chat_input("Ask me anything...")

if user_input:
    # Store user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Get AI response
    response = chain.invoke({"question": user_input})

    # Store response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)