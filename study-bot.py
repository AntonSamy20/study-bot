import os
import streamlit as st
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, AIMessage

load_dotenv()
api_key = os.getenv("groq_api_key")

llm = ChatGroq(api_key=api_key, model="meta-llama/llama-4-maverick-17b-128e-instruct", temperature=0.7)

st.set_page_config(page_title="Study Assistant Bot", page_icon="📚")
st.title("📚 Study Assistant Bot")
st.write("Ask any question in programming, math, or electronics ✨")



if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if st.button("Clear Session"):
    st.session_state.chat_history = []

user_input = st.text_input("Enter your question here:")

if st.button("Send") and user_input:
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    history_text = "\n".join([msg.content for msg in st.session_state.chat_history if isinstance(msg, HumanMessage)])
    prompt_template = PromptTemplate(
        input_variables=["question"],
        template="""
You are a smart tutor specialized in Electronics and Computer Engineering. 
Explain the following conversation/questions in a way that is detailed, clear, and practical for an engineering student: {question}

- If it is about programming → give code examples.
- If it is about electronics → explain with diagrams or real-world applications.
- If it is about math → show step-by-step solutions.
- If it is about algorithms → give pseudocode and complexity.
"""
    )
    formatted_prompt = prompt_template.format(question=history_text)
    response = llm([HumanMessage(content=formatted_prompt)])
    st.session_state.chat_history.append(AIMessage(content=response.content))

for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        st.markdown(f"**You:** {msg.content}")
    else:
        st.markdown(f"**Assistant:** {msg.content}")
