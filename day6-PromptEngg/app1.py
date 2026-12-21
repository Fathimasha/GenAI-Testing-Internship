# Step 1: Import Libraries 
#from langchain_groq import ChatOpenAI
from langchain_groq import ChatGroq
import streamlit as st

#Step 2: use dotenv
from dotenv import load_dotenv
load_dotenv()

# Step 3: model name
# #model = ChatOpenAI(model='gpt-4o')

model = ChatGroq(model="openai/gpt-oss-20b")
# prompt=st.text_input("Enter your prompt: ")
# result = model.invoke(prompt)
# if st.button('Submit'):
#     st.write(result.content)

###Storing the conversation in a list
li=[]

while True:
    prompt=input("Enter your prompt: ")
    li.append(prompt)
    result = model.invoke(li)
    li.append(result)
    print(result.content)