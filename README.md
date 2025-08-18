🧠 ChatGPT-like Personal Chatbot

A conversational AI chatbot built with LangGraph, LangChain, and Streamlit, designed to function like ChatGPT. It supports resumable conversations, persistent history storage, and a modern web-based UI powered by Streamlit.

🚀 Features

ChatGPT-like conversations using advanced LLMs (Groq backend with llama3-70b-8192 or mixtral-8x7b-32768).

Resume Chat – pick up previous conversations from where you left off.

Conversation History stored in SQLite database (chatbot.db).

Persistent State Management via LangGraph checkpoints.

Streamlit Frontend for an interactive and user-friendly chat experience.

Environment Variable Support with .env for API keys and config.

📂 Project Structure
.
├── chatbot_backend.py      # Backend logic with LangGraph & LangChain
├── streamlit_frontend.py # Streamlit frontend (your UI file)
├── chatbot.db              # SQLite database storing chat history
└── README.md               # Project documentation

⚙️ Installation

Clone the repo

git clone https://github.com/hellymacwan/AI_Chatbot.git
cd chatbot


Create a virtual environment

python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)


Install dependencies

pip install -r requirements.txt


Set up environment variables
Create a .env file in the root directory:

GROQ_API_KEY=your_groq_api_key

▶️ Usage
Run the backend (LangGraph + SQLite checkpointing)

The backend is handled by chatbot_backend.py, which manages:

State graph

Conversation flow

History saving & retrieval

If needed, you can run it as a service:

python chatbot_backend.py

Run the Streamlit frontend

Launch the interactive chat UI:

streamlit run app.py

💾 Conversation History

All chat sessions are stored in SQLite (chatbot.db).

Each conversation has a thread ID, making it possible to resume past conversations.

To fetch all threads:

from chatbot_backend import retrieve_all_threads
print(retrieve_all_threads())

🛠 Tech Stack

LangGraph – stateful graph-based workflow for LLMs.

LangChain – LLM orchestration & message handling.

Groq – LLM API provider.

SQLite – lightweight DB for conversation history.

Streamlit – modern UI framework for chat apps.

📌 Example
Start a new conversation
User: Hi, what’s the weather like today?
Bot: Hello! I don’t have live weather data, but I can help you with general forecasts.

Resume a conversation

Open the chatbot UI.

Select a previous thread from history.

Continue chatting from where you left off.

📖 Roadmap

 Add user authentication for personalized chat history.

 Support multiple LLM providers (OpenAI, Anthropic, etc.).

 Export conversation history as PDF/Markdown.

 Add voice input/output.

🤝 Contributing

Contributions are welcome!

Fork the repo

Create a new branch (feature/xyz)

Commit changes

Submit a PR 🚀

📜 License

This project is licensed under the MIT License.
