import streamlit as st
from groq import Groq
import PyPDF2

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def extract_pdf_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

st.title("📄 PDF Chatbot")
st.subheader("Upload a PDF and ask anything!")

pdf_file = st.file_uploader("Upload your PDF", type="pdf")

if pdf_file:
    pdf_text = extract_pdf_text(pdf_file)
    st.success("✅ PDF uploaded successfully!")
    question = st.text_input("Ask a question about your PDF:")
    if question:
        with st.spinner("Thinking... 🤔"):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": f"Answer questions based on this document:\n{pdf_text}"},
                    {"role": "user", "content": question}
                ]
            )
            st.write("🤖 Answer:", response.choices[0].message.content)