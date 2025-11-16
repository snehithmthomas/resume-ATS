import streamlit as st
import tempfile
from extract_text import extract_text
from scoring import compute_ats_score

st.set_page_config(page_title="ATS Resume Screening", layout="centered")
st.title("📄 ATS Resume Screening AI")
st.write("Upload your resume and paste the job description to get an ATS score.")

jd_text = st.text_area("Paste Job Description here", height=180)

resume = st.file_uploader("Upload Resume (PDF, DOCX, TXT)", 
                          type=["pdf", "docx", "txt"])

if st.button("Calculate ATS Score"):
    if resume and jd_text.strip() != "":
        
        # store resume temporarily
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(resume.read())
            tmp_path = tmp.name
        
        # extract raw text
        resume_text = extract_text(tmp_path, resume.type)

        score, skills = compute_ats_score(resume_text, jd_text)

        st.subheader("⭐ ATS Score")
        st.metric(label="Score (0-100)", value=score)

        st.subheader("🧠 Skills Matched")
        st.write(skills)

        st.subheader("📄 Resume Text (Extracted)")
        with st.expander("Show Text"):
            st.write(resume_text)

    else:
        st.error("Upload a resume and enter a job description.")
