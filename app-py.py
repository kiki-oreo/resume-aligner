import streamlit as st
import pdfplumber
import docx

from sentence_transformers import SentenceTransformer, util
model = SentenceTransformer('all-MiniLM-L6-v2')

st.title("AI Resume Aligner")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf","docx"])

job_description = st.text_area("Paste Job Description")


skills_db = [
"python","java","c++","sql","machine learning","deep learning",
"data analysis","tensorflow","pytorch","nlp","docker","kubernetes",
"git","linux","javascript","react","node","html","css"
]


def extract_resume_text(file):

    if file.name.endswith(".pdf"):
        with pdfplumber.open(file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    elif file.name.endswith(".docx"):
        doc = docx.Document(file)
        text = "\n".join([p.text for p in doc.paragraphs])
        return text


def extract_skills(text):

    text = text.lower()
    found = []

    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return found


if st.button("Analyze Resume"):

    if uploaded_file is None or job_description == "":
        st.warning("Please upload a resume and paste a job description.")
        st.stop()    

    resume_text = extract_resume_text(uploaded_file)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched = set(resume_skills) & set(job_skills)
    missing = set(job_skills) - set(resume_skills)

    keyword_score = (len(matched) / len(job_skills)) * 100 if job_skills else 0


    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    job_embedding = model.encode(job_description, convert_to_tensor=True)

    similarity = util.cos_sim(resume_embedding, job_embedding)
    semantic_score = float(similarity) * 100


    st.subheader("Results")

    st.write("ATS Keyword Score:", round(keyword_score,2), "%")
    st.write("Semantic Similarity Score:", round(semantic_score,2), "%")

    st.write("Matched Skills:", matched)

    st.write("Missing Skills:", missing)

    st.subheader("Suggestions")

    for skill in missing:
        st.write("Add project or experience related to", skill)