#Step 1: langChain Framework
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv() #Loading the environment variables from .env file

#Step 2: LLM-->Api Key(openAI/Groq/Gemini/antropic/huggingface)
model = ChatOpenAI(model='gpt-4o', temperature=0.5, max_tokens=100) #Using the OpenAI API key to access the model

li=[]

#step 3: User query(prompt)
while True:
   prompt=input('Enter your prompt:')
   li.append(prompt)
   result=model.invoke(li)
   #step 4: Output the result
   li.append(result)
   print(result.content)