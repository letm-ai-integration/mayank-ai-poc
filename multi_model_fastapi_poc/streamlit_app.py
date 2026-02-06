import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Multi-Model Chat", page_icon="🤖")

st.title("🤖 Multi-Model Chat Interface")

model_type = st.selectbox("Select Model", ["groq", "ollama", "openai", "huggingface"])

prompt = st.text_area("Your Prompt", placeholder="Enter your question...", height=100)

if st.button("Send", type="primary"):
    if not prompt:
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Generating response..."):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"model_type": model_type, "prompt": prompt}
                )
                if response.status_code == 200:
                    result = response.json()["response"]
                    st.success("Response:")
                    st.write(result)
                else:
                    st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
            except Exception as e:
                st.error(f"Error: {str(e)}")
