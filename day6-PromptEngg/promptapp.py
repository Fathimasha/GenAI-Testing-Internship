from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
# import streamlit as st

from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")

# prompt1=[(system),(user)]#list of tuples
# prompt1=[('system','behave like a java developer'),('user', 'Write a program to sort an array')]
# prompt2=[{'role':'system','content':'You are a helpful assistant.'}]#list of dictionaries
# prompt2=[{'role':'system','content':'behave like a java developer'},
#          {'role':'user','content':'write a program to sort an array'}]
# while True:
#     query=input("Enter your query: ")
#     prompt3=[{'role':'user', 'content':query}]

# prompt4=Dynamic prompt
# History=[]
# while True:
#     query=input("Enter your query: ")
#     History.append(query)
#     result=model.invoke(History)
#     History.append(result)
#     print(History)

# prompt3=ChatPromptTemplate
# template=ChatPromptTemplate([('system','you are a translator and please translate the text to {language}'),
#                            ('user','{query}')])

# # template2=ChatPromptTemplate([('system','you are a {language} programmer'),
# #                            ('user','write a program on {topic}')])
# language=st.selectbox("Select the language", ['telugu','hindi','english','korean', 'japanese','urdu'], key='language')
# input=st.text_input("Enter your query: ")

history=[]
while True:
    query=input("Enter your Query: ")
    history.append(query)
    prompt=[{'role':'user', 'content':query}]
    res=model.invoke(history)
    history.append(res)
    if query.lower()=='exit':
        break
    print(res.content)
