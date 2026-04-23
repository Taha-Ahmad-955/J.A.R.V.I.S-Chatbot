J.A.R.V.I.S AI Chatbot

An interactive AI chatbot built using Streamlit and Google Gemini API with LangChain integration. This project provides a modern chat-based interface with real-time responses and session-based memory.

Setup Instructions
1. Create Virtual Environment
python -m venv venv
2. Activate Virtual Environment
venv\Scripts\activate.bat
3. Install Dependencies

Make sure you are in the project directory, then run:

pip install -r requirements.txt
Environment Variables

Create a .env file in the root directory and add your API key:

GOOGLE_API_KEY=your_api_key_here
Run the Application
streamlit run filename.py

Replace filename.py with your actual Python file name.

Requirements
streamlit
python-dotenv
langchain-core
langchain-google-genai
Features
Chat-based UI
Real-time AI responses
Session-based chat memory
Clean and interactive interface
