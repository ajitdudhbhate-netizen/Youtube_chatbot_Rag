import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM

load_dotenv()

st.title("Gemma Chatbot")   

input_text=st.text_input("enter your question: ")
model=OllamaLLM(model="tinyllama", base_url="http://localhost:11434")

if input_text:
    response=model.invoke(input_text)
    st.write(response)