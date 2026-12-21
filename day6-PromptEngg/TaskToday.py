#write an essay on {animal} in {no.of line}

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")

prompt_template=ChatPromptTemplate([('system','you are a essay writer and please write an essay on {animal} in {no_of_lines} lines'),
                           ('user','write an essay on {animal} in {no_of_lines} lines')])
animal=st.selectbox("Select the animal", ['dog','cat','elephant','tiger', 'lion','cow'], key='animal')
no_of_lines=st.selectbox("Enter the number of lines: ", ['1', '2', '3', '4', '5'], key='no_of_lines')


prompt=prompt_template.invoke({'animal':animal, 'no_of_lines':no_of_lines})
res=model.invoke(prompt)
if st.button('Submit'):
    st.write(res.content)
