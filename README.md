# 🚀 LangChain Practice Projects

A collection of beginner-friendly LangChain projects built while learning Prompt Engineering, Prompt Templates, and LangChain Expression Language (LCEL) using Google's Gemini models.

This repository demonstrates how to build simple yet practical LLM-powered applications using LangChain.

---

## 📌 Projects

### 1. 🤖 AI Chatbot

A simple conversational chatbot built using LangChain and Google Gemini.

#### Features
- Uses Google Gemini as the LLM
- Prompt-based conversation
- Simple LangChain pipeline
- Beginner-friendly implementation

**Input**
- User query

**Output**
- AI-generated response

---

### 2. 📧 Email Generator

Generates professional emails from a given topic.

#### Features
- Professional email writing
- Structured email format
- Formal and natural language generation

**Input**
- Email topic

**Output**
- Subject line
- Greeting
- Email body
- Closing

---

### 3. 💻 Code Explainer

Explains source code in a beginner-friendly manner.

#### Features
- Step-by-step explanation
- Purpose of the code
- Variables and functions explained
- Expected output
- Beginner tips

**Input**
- Code snippet

**Output**
- Human-readable explanation

---

### 4. 📄 Resume Analyzer

Acts as an AI recruiter to analyze resumes for a specific domain.

#### Features
- Resume summary
- Key skills extraction
- Strength analysis
- Weakness identification
- Role suitability assessment

**Input**
- Resume text
- Target domain

**Output**
- Resume analysis report

---

## 🛠️ Tech Stack

- Python
- LangChain
- LangChain Core
- Google Gemini API
- python-dotenv

---

## 📂 Project Structure

```text
langchain-chatbot/
│
├── chatbot.py
├── email_generator.py
├── code_explainer.py
├── resume_analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/archit-kumar-21/langchain-chatbot.git
```

Move into the project directory

```bash
cd langchain-chatbot
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_google_api_key
```

---

## ▶️ Running the Projects

### AI Chatbot

```bash
python chatbot.py
```

### Email Generator

```bash
python email_generator.py
```

### Code Explainer

```bash
python code_explainer.py
```

### Resume Analyzer

```bash
python resume_analyzer.py
```

---

## 📚 Concepts Practiced

- Prompt Engineering
- ChatPromptTemplate
- Prompt Variables
- LangChain Expression Language (LCEL)
- Runnable Chains
- Google Gemini Integration
- Environment Variables
- LLM Configuration

---

## 📦 Requirements

```
langchain
langchain-core
langchain-google-genai
python-dotenv
```

---

## 🎯 Learning Goal

This repository is part of my LangChain learning journey. It focuses on understanding the fundamentals of building LLM applications before moving on to advanced topics such as:

- Output Parsers
- Chains
- Retrieval-Augmented Generation (RAG)
- Agents
- LangGraph
- Memory
- Tool Calling

---

## 👨‍💻 Author

**Archit Kumar**

GitHub: https://github.com/archit-kumar-21