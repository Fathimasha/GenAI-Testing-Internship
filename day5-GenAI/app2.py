from langchain_openai import ChatOpenAI
import streamlit as st
from dotenv import load_dotenv
load_dotenv() #Loading the environment variables from .env file

#Step 2: LLM-->Api Key(openAI/Groq/Gemini/antropic/huggingface)
model = ChatOpenAI(model='gpt-4o', temperature=0.5, max_tokens=100) #Using the OpenAI API key to access the model

prompt = st.text_input('Enter your prompt:')
if st.button('Submit'):
    result = model.invoke(prompt)
    st.write(result.content)