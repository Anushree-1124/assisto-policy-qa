import streamlit as st
import openai
from PyPDF2 import PdfReader
import os

# Set your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_text(file):
    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    else:
        return file.read().decode("utf-8")

def load_prompt():
    with open("prompts/system_prompt.txt", "r") as f:
        return f.read()

st.set_page_config(page_title="Policy Q&A Assistant", layout="centered")

st.title("📄 Insurance Policy Q&A Assistant")
st.write("Upload your insurance policy and ask questions in simple language.")

uploaded_file = st.file_uploader("Upload Policy Document (PDF or TXT)", type=["pdf", "txt"])

if uploaded_file:
    policy_text = extract_text(uploaded_file)
    st.success("Policy document loaded successfully!")

    question = st.text_input("Ask a question about the policy:")

    if st.button("Get Answer") and question:
        system_prompt = load_prompt()

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": f"Policy Document:\n{policy_text}\n\nQuestion:\n{question}"
                }
            ],
            temperature=0
        )

        answer = response["choices"][0]["message"]["content"]
        st.subheader("Answer:")
        st.write(answer)
