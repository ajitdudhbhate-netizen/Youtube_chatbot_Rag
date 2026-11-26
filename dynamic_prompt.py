
import streamlit as st

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Streamlit application title
st.title("RGC Prompt Template Chatbot")

# User inputs
role = st.selectbox(
    "Select your role",
    ["AI Engineer", "Data Scientist", "Data Analyst", "Data Engineer"]
)

goal = st.text_input("What goal you have in mind")

context = st.text_area("Tell me about your experience")

# Create PromptTemplate
prompt_template = PromptTemplate(
    template="""
    You are a senior {role} working in a company.

    Your goal is: {goal}

    Your experience is: {context}

    Based on the above information, provide a detailed,
    structured and practical response.
    """,
    input_variables=["role", "goal", "context"]
)

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o")

# Generate response on button click
if st.button("Answer"):

    if not goal.strip() or not context.strip():
        st.warning("Please enter your goal and experience.")

    else:
        with st.spinner("Generating your answer..."):

            # Generate prompt
            prompt = prompt_template.invoke({
                "role": role,
                "goal": goal,
                "context": context
            })

            # Get response from OpenAI
            response = model.invoke(prompt)

            # Display response
            st.subheader("Your Answer")
            st.write(response.content)
