# LangChain Chatbot with Google Gemini

A simple AI chatbot built using **LangChain** and **Google Gemini** (`gemini-2.5-flash`). The chatbot accepts user input from the terminal and generates responses using Google's Generative AI model.

## Features

* 🤖 Chat with Google Gemini
* 🔗 Built using LangChain Expression Language (LCEL)
* 🔐 Secure API key management with `.env`
* 💬 Interactive command-line interface
* 📦 Easy setup with `requirements.txt`

## Project Structure

```text
langchain-chatbot/
│── app.py
│── requirements.txt
│── README.md
│── .env
└── venv/
```

## Prerequisites

* Python 3.10 or later
* A Google AI API key

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd langchain-chatbot
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add your Google AI API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

## Running the Application

Start the chatbot by running:

```bash
python app.py
```

Example:

```text
You: What is LangChain?

Bot: LangChain is a framework for building applications powered by large language models...
```

## Technologies Used

* Python
* LangChain
* Google Gemini
* python-dotenv

## Code Overview

The application:

1. Loads environment variables from `.env`.
2. Initializes the Google Gemini model.
3. Creates a prompt template using LangChain.
4. Accepts user input.
5. Sends the prompt to the LLM.
6. Prints the generated response.

## Requirements

Install all dependencies with:

```bash
pip install -r requirements.txt
```

## License

This project is licensed under the MIT License.

## Author

**Archit Kumar**
git