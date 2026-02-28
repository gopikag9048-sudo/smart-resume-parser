import streamlit as st
import pandas as pd
from utils import extract_text_from_pdf, extract_text_from_docx, clean_text
from parser import parse_resume

st.title("Smart Resume Parser")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

if uploaded_file:

    if uploaded_file.name.endswith(".pdf"):
        text = extract_text_from_pdf(uploaded_file)
    else:
        text = extract_text_from_docx(uploaded_file)

    cleaned_text = clean_text(text)
    parsed_data = parse_resume(cleaned_text)

    st.subheader("Extracted Information")
    st.json(parsed_data)

    df = pd.DataFrame(dict([(k, pd.Series(v if isinstance(v, list) else [v])) for k, v in parsed_data.items()]))
    st.dataframe(df)

    st.download_button(
        "Download JSON",
        data=str(parsed_data),
        file_name="resume_data.json"
    )