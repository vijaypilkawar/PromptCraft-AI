
import streamlit as st
from google import genai

st.set_page_config(page_title="PromptCraft AI")

st.title("✨ PromptCraft AI")
st.write("Your personal Prompt Engineering Assistant")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)
except Exception:
    st.error("Please add your Gemini API key in Streamlit Secrets.")
    st.stop()

task = st.selectbox(
    "Choose your task",
    [
        "Generate a prompt",
        "Improve a prompt",
        "Explain a prompt",
        "Evaluate a prompt"
    ]
)

user_input = st.text_area("Enter your idea or prompt")

if st.button("Generate"):
    if user_input.strip():
        instructions = {
            "Generate a prompt": "Create a professional prompt from this idea.",
            "Improve a prompt": "Improve this prompt with clarity and detail.",
            "Explain a prompt": "Explain this prompt in simple language.",
            "Evaluate a prompt": "Evaluate this prompt and suggest improvements."
        }

        with st.spinner("AI is thinking..."):
            try:
                response = client.models.generate_content(
                    model="model="gemini-3.5-flash-lite",",
                    contents=instructions[task] + "\n\n" + user_input
                )
                st.subheader("Your Result")
                st.write(response.text)

            except Exception as error:
                st.error(f"Error: {error}")
    else:
        st.warning("Please enter your prompt.")
