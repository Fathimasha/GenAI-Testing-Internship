# Generative AI Internship

## About

This repository documents my day-to-day learning journey during my Generative AI Internship. It includes theoretical concepts, practical implementations, Python programs, coding exercises, assignments, and mini projects.

The objective is to gain hands-on knowledge of Generative AI, Large Language Models (LLMs), Prompt Engineering, LangChain, and related technologies by implementing concepts through practical applications.

## Technologies & Tools

- **Programming Language:** Python
- **Data Handling:** Pandas
- **Generative AI Frameworks:** LangChain, LangGraph
- **LLM Providers:** OpenAI, Google Gemini, Groq
- **Application Development:** Streamlit, FastAPI
- **Version Control:** Git and GitHub
- **Project Management:** Jira
- **Development Environment:** VS Code, Jupyter Notebook

---

# Daily Learning Progress

## Day 1 – Fundamentals of Data Handling and Generative AI

### Topics Covered

- Data Handling and its importance
- Types of data structures: Series, DataFrame, and Panel
- Introduction to Pandas
- Creating Series and DataFrames
- Accessing local files using Pandas
- Basic Pandas functionalities
- Basic statistical operations
- Data selection using `loc` and `iloc`
- Filtering data using multiple conditions
- Software Development Life Cycle (SDLC)
- Introduction to Git and GitHub
- Introduction to Jira
- Introduction to Artificial Intelligence and Generative AI
- Types of AI: Machine Learning, Deep Learning, and Generative AI
- Introduction to LLMs and popular LLM providers
- Introduction to LangChain Framework
- Basic components of an LLM application
- Tokens and Context Window
- Virtual Environments and dependency management
- Temperature in LLMs
- Understanding LLM response content and metadata
- Introduction to Prompt Engineering
- Static and Dynamic Prompts
- Dynamic Prompt implementation using Lists, Dictionaries, and ChatPromptTemplate

### Knowledge Gained

- Understood how Pandas helps in handling and analyzing structured data.
- Learned the difference between Series and DataFrames.
- Gained practical knowledge of reading local datasets and performing data operations.
- Understood how `loc` and `iloc` access rows and columns differently.
- Learned to apply multiple filtering conditions to extract specific records.
- Understood the basic stages of the Software Development Life Cycle.
- Learned how Git tracks code changes and how GitHub stores repositories online.
- Gained an understanding of Jira for task management and issue tracking.
- Understood the difference between traditional AI approaches and Generative AI.
- Learned about different LLM providers and their applications.
- Understood how LangChain connects LLMs with prompts and application logic.
- Learned the importance of tokens and context windows in LLMs.
- Learned to create and activate Python virtual environments.
- Understood how temperature affects the randomness of LLM responses.
- Learned the difference between generated content and response metadata.
- Understood how prompt structure and instructions influence LLM outputs.
- Learned the difference between static and dynamic prompts.

### Practical Commands

**1. Create a project folder and open it in VS Code**

```powershell
mkdir GenAI
cd GenAI
code .
```

**2. Create a virtual environment**

```powershell
python -m venv venv
```

**3. Activate the virtual environment**

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Upgrade pip**

```powershell
python -m pip install --upgrade pip
```

**5. Install required packages**

```powershell
pip install pandas
pip install langchain
pip install langchain-openai
pip install streamlit
python-dotenv
```

**Note:** To install `python-dotenv`, use:

```powershell
pip install python-dotenv
```

**6. Create a requirements file**

```powershell
pip freeze > requirements.txt
```

**7. Install dependencies from requirements.txt**

```powershell
pip install -r requirements.txt
```

**8. Verify installed packages**

```powershell
pip list
pip show pandas
pip show langchain
```

**9. Run a Python program**

```powershell
python app.py
```

**10. Run a Streamlit application**

```powershell
streamlit run app.py
```

**11. Deactivate the virtual environment**

```powershell
deactivate
```

### Git Commands Practiced

```bash
git init
git status
git add .
git commit -m "Add Day 1 learning notes"
git remote add origin <repository-url>
git branch -M main
git push -u origin main
git pull
```

---

## Day 4 – Data Handling using Pandas

### Topics Covered
- Data manipulation using Pandas
- Reading and handling datasets
- DataFrame operations
- Data selection and filtering
- Basic statistical analysis

### Knowledge Gained
- Learned to load and inspect datasets.
- Practiced selecting specific rows and columns.
- Understood how to filter and analyze data.
- Gained experience working with real-world datasets such as Sample Superstore.

### Practical Implementation
- Sample Superstore dataset analysis
- Pandas exercises and data manipulation programs

---

## Day 5 – Introduction to Generative AI and LLM Applications

### Topics Covered
- Introduction to Generative AI
- Understanding LLMs
- Connecting LLMs using API keys
- Introduction to LangChain
- Basic LLM application development
- Generating responses using model invocation

### Knowledge Gained
- Learned how to connect an LLM provider through an API.
- Understood how user prompts are passed to an LLM.
- Practiced generating responses using LangChain.
- Learned how to access model output and response metadata.
- Gained basic experience building Python-based GenAI applications.

### Practical Implementation
- LLM integration using LangChain
- OpenAI API integration
- Basic question-answering applications
- Python-based LLM programs

---

## Day 6 – Prompt Engineering

### Topics Covered
- Introduction to Prompt Engineering
- Prompt structure and design
- Static Prompts
- Dynamic Prompts
- Dynamic prompts using lists of tuples
- Dynamic prompts using dictionaries
- ChatPromptTemplate
- Semi-dynamic prompts
- Prompt history
- Streamlit-based prompt applications

### Knowledge Gained
- Understood how to write effective prompts.
- Learned how roles and instructions improve response quality.
- Practiced passing dynamic values into prompts.
- Understood the use of ChatPromptTemplate.
- Learned how prompt history can maintain previous interactions.
- Gained experience creating interactive prompt applications using Streamlit.

### Practical Implementation
- Prompt engineering exercises
- Dynamic prompt generation
- Streamlit prompt application
- Prompt history implementation

---

# Environment Setup Guide

## Prerequisites

Install the following before starting:

- Python
- VS Code
- Git
- GitHub account
- Required API key (OpenAI / Gemini / Groq, depending on the project)

## Create and Activate Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

## Install Project Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configure Environment Variables

Create a `.env` file in the project directory.

Example:

```env
OPENAI_API_KEY=your_api_key_here
```

Load environment variables in Python:

```python
from dotenv import load_dotenv

load_dotenv()
```

**Security:** Never upload `.env` files or API keys to GitHub.

## Run Applications

For normal Python applications:

```powershell
python app.py
```

For Streamlit applications:

```powershell
streamlit run app.py
```

To deactivate the environment:

```powershell
deactivate
```

---

# Git and GitHub – Daily Update Commands

Use these commands whenever new files or changes are added:

```bash
git status
git add .
git commit -m "Add daily learning and practical work"
git push
```

---

# Learning Outcomes

Through this internship, I aim to:

- Develop a strong foundation in Generative AI.
- Understand and work with different LLM providers.
- Build practical applications using LangChain and LangGraph.
- Improve prompt engineering and Python programming skills.
- Understand embeddings, vector databases, and RAG.
- Develop AI-powered applications and intelligent agents.
- Gain practical experience with real-world GenAI use cases.

---

## Repository

**GitHub:** [GenAI-Testing-Internship](https://github.com/Fathimasha/GenAI-Testing-Internship)

*This repository is continuously updated with daily topics, practical implementations, commands, and key learnings throughout my Generative AI Internship.*
