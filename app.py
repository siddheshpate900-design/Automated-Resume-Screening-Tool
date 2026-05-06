import streamlit as st
import pandas as pd
import os
from src.extract_text import extract_text
from src.rank_resumes import rank_resumes

st.set_page_config(page_title="Resume Screening Tool", layout="wide")

st.title("📄 Automated Resume Screening Tool")

# Upload resumes
uploaded_files = st.file_uploader(
    "Upload Resumes (PDF, DOCX, TXT)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

# Job description input
job_desc = st.text_area("Enter Job Description")

if st.button("🔍 Analyze Resumes"):

    if not uploaded_files:
        st.error("Please upload at least one resume")
    elif job_desc.strip() == "":
        st.error("Please enter job description")
    else:
        resume_names = []
        resume_texts = []

        # Create temp folder
        os.makedirs("temp_resumes", exist_ok=True)

        for file in uploaded_files:
            file_path = os.path.join("temp_resumes", file.name)

            # Save file temporarily
            with open(file_path, "wb") as f:
                f.write(file.read())

            text = extract_text(file_path)

            if text.strip() != "":
                resume_names.append(file.name)
                resume_texts.append(text)

        # Rank resumes
        df = rank_resumes(resume_names, resume_texts, job_desc.lower())

        st.success("✅ Analysis Complete")

        # Show results
        st.dataframe(df)

        # Download CSV
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "📥 Download Results",
            csv,
            "results.csv",
            "text/csv"
        )