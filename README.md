# Groq AI Chatbot

A simple Streamlit chatbot powered by the Groq API.

## 1. Requirements
- Python 3.9 or newer
- A Groq API key
- Internet connection

## 2. Open the project folder in VS Code

Open a terminal in this folder.

## 3. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the app with the venv's Python directly:
```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## 4. Install packages

```powershell
python -m pip install -r requirements.txt
```

## 5. Configure your API key

1. Copy `.env.example` and name the copy `.env`.
2. Open `.env`.
3. Replace `your_groq_api_key_here` with your own Groq API key.
4. Save the file.

Do not upload `.env` to GitHub or share it with anyone.

## 6. Run the chatbot

```powershell
python -m streamlit run app.py
```

Streamlit will show a local URL (usually http://localhost:8501). Open it in your browser.

## How it works

1. Streamlit displays the chat interface.
2. The user enters a message.
3. Python adds the message to the conversation history.
4. The Groq Python SDK sends the system prompt and conversation history to the selected model.
5. The response streams back and appears in the chat window.
6. The conversation is kept in Streamlit session state while the session is active.

The API key stays on the Python server side; it is not placed in frontend JavaScript.

##live
https://simplechatagent.streamlit.app/
