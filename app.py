'''# app.py
import streamlit as st
import requests

st.set_page_config(page_title="Ollama Chat", page_icon="🧠")

st.title("🧠 Chat with Ollama")

# Text input box for user query
query = st.text_input("Enter your question:", "")

if st.button("Ask"):
    if query.strip() == "":
        st.warning("Please enter a question!")
    else:
        with st.spinner("Ollama is thinking..."):
            try:
                # Send request to local Ollama API
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={"model": "phi3", "prompt": query},
                    stream=True,
                )
                answer = ""
                for line in response.iter_lines():
                    if line:
                        data = line.decode("utf-8")
                        if '"response":"' in data:
                            answer += data.split('"response":"')[1].split('"')[0]
                st.success(answer)
            except Exception as e:
                st.error(f"Error connecting to Ollama: {e}")
'''

# app.py
import streamlit as st
import requests
import json

# Page Configuration
st.set_page_config(
    page_title="🧠 Ollama Chat",
    page_icon="🤖",
    layout="centered",
)

# Title & Description
st.markdown("<h1 style='text-align: center;'>🤖 Chat with Ollama</h1>", unsafe_allow_html=True)
st.markdown(
    "Talk to your local **Phi-3 Mini** model. Type a question and get answers instantly!"
)

# Session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
query = st.text_input("Your question:")

if st.button("Ask") and query.strip():
    with st.spinner("Ollama is thinking..."):
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={"model": "phi3", "prompt": query},
                stream=True,
            )

            answer = ""
            for line in response.iter_lines():
                if line:
                    data = line.decode("utf-8")
                    try:
                        obj = json.loads(data)
                        if "response" in obj:
                            answer += obj["response"]
                    except json.JSONDecodeError:
                        pass

            # Save conversation
            st.session_state.history.append(("You", query))
            st.session_state.history.append(("Phi-3 Mini", answer))

        except Exception as e:
            st.error(f"Error connecting to Ollama: {e}")

# Display conversation
for speaker, message in st.session_state.history:
    if speaker == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Phi-3 Mini:** {message}")
