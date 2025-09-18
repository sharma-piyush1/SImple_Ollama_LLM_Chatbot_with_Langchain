import os

from dotenv import load_dotenv
from langchain_ollama import OllamaLLM
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Langsmith Tracking

# os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
# os.environ["LANGCHAIN_TRACING_V2"] = "true"
# os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")


# Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that answers questions."),
        ("user", "Question: {question}")

    ]
)

# Streamlit Framework

st.title("Ollama Chatbot")
input_text = st.text_input("What's on your mind?")

# parser

parser = StrOutputParser()


# Choose the LLM
llm = OllamaLLM(model="llama3.2")


# BUild the chain (Prompt + LLM + Parser)

chain = prompt | llm | parser

if input_text:
    st.write(chain.invoke({"question": input_text}))


