import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq, AuthenticationError, RateLimitError, APIConnectionError, APIStatusError


load_dotenv()

MODEL_NAME = "openai/gpt-oss-20b"
SYSTEM_PROMPT = (
    "You are a helpful, clear, and friendly AI assistant. "
    "Give accurate answers, explain technical topics step by step, "
    "and say when you are unsure."
)

st.set_page_config(
    page_title=" AI Chatbot",
    page_icon="💬",
    layout="centered",
)


st.markdown(
    """
    <style>
      .main .block-container {max-width: 900px; padding-top: 2rem;}
      [data-testid="stChatMessage"] {border-radius: 14px;}
      .app-subtitle {color: #8b949e; margin-top: -12px;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("💬  AI Chatbot")
st.markdown(
    '<p class="app-subtitle">A simple conversational assistant .</p>',
    unsafe_allow_html=True,
)

api_key = os.getenv("GROQ_API_KEY")

with st.sidebar:
    st.header("Settings")
    st.caption(f"Model: `{MODEL_NAME}`")
    st.caption("Powered by Groq API")
    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.divider()
   

if "messages" not in st.session_state:
    st.session_state.messages = []

if not api_key:
    st.error(
        "Something went wrong "
        
    )
    st.stop()


client = Groq(api_key=api_key)


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_prompt = st.chat_input("Ask me anything...")

if user_prompt:
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    
    api_messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *st.session_state.messages,
    ]

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""

        try:
            stream = client.chat.completions.create(
                model=MODEL_NAME,
                messages=api_messages,
                temperature=0.7,
                max_completion_tokens=1024,
                stream=True,
            )

           
            for chunk in stream:
                token = chunk.choices[0].delta.content
                if token:
                    full_response += token
                    response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)

            st.session_state.messages.append(
                {"role": "assistant", "content": full_response}
            )

        except AuthenticationError:
            response_placeholder.error(
                "Authentication failed. Check that GROQ_API_KEY in your .env "
                "file is correct and active."
            )
        except RateLimitError:
            response_placeholder.error(
                "Rate limit reached. Please wait a little and try again."
            )
        except APIConnectionError:
            response_placeholder.error(
                "Could not connect to . Check your internet connection."
            )
        except APIStatusError as exc:
            response_placeholder.error(
                f" API returned an error (HTTP {exc.status_code}). "
                "Check the model and your  account limits."
            )
        except Exception as exc:
            response_placeholder.error(f"Unexpected error: {exc}")


