# 🏆 AI-Powered Sports Quiz Generation Agent

An intelligent Sports Quiz Generator built using **Python**, **Streamlit**, **Google Gemini AI**, **ChromaDB**, and **DuckDuckGo Search**. The application generates engaging multiple-choice sports quizzes using **Retrieval-Augmented Generation (RAG)** by combining information from a local knowledge base and live web search.

---

## 📌 Project Overview

The AI-Powered Sports Quiz Generation Agent allows users to:

* Select a sport
* Choose a difficulty level
* Generate AI-powered multiple-choice quiz questions
* View correct answers with explanations
* Score their performance

The application improves factual accuracy by combining:

* Local sports knowledge stored in **ChromaDB**
* Recent sports information retrieved through **DuckDuckGo Search**
* Google's **Gemini AI** for question generation

---

## 🚀 Features

* AI-generated sports quizzes
* Multiple sports support
* Easy, Medium, and Hard difficulty levels
* Retrieval-Augmented Generation (RAG)
* Live web search integration
* ChromaDB knowledge retrieval
* Score calculation
* Answer explanations
* Interactive Streamlit interface

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* ChromaDB
* DuckDuckGo Search (DDGS)
* JSON
* Git & GitHub

---

## 📂 Project Structure

```text
sports-quiz-agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sports_facts.json
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── generator.py
│   ├── parser.py
│   ├── prompts.py
│   └── search.py
│
└── chroma_db/
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/harinielluru/sports-quiz-agent.git
```

Navigate to the project folder:

```bash
cd sports-quiz-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser and visit:

```
http://localhost:8501
```

---


## 🔮 Future Enhancements

* User authentication
* Leaderboard
* Timer-based quizzes
* More sports categories
* Voice-enabled quiz generation
* Export quiz to PDF
* Performance analytics

---

## 📄 License

This project is created for educational and internship purposes.
