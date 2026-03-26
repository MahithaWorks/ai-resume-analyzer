import streamlit as st
from utils import extract_text_from_pdf, extract_skills, match_skills, give_suggestions, get_verdict

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# Minimal premium styling
st.markdown("""
    <style>
    .title {
        text-align: center;
        font-size: 38px;
        font-weight: 600;
        margin-bottom: 5px;
    }
    .subtitle {
        text-align: center;
        color: #6c757d;
        margin-bottom: 25px;
    }
    .section {
        margin-top: 25px;
        margin-bottom: 10px;
        font-size: 20px;
        font-weight: 600;
    }
    .box {
        padding: 12px;
        border-radius: 8px;
        background-color: #f8f9fa;
        border: 1px solid #eaeaea;
        margin-bottom: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart resume feedback with job matching</div>', unsafe_allow_html=True)

# Input Section
st.markdown("### Upload & Analyze")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_input = st.text_area("Paste Job Description")

# Process
if uploaded_file and job_input:

    text = extract_text_from_pdf(uploaded_file)
    user_skills = extract_skills(text)
    job_skills = extract_skills(job_input)

    if not job_skills:
        st.warning("Enter a proper job description with skills like Python, ML, SQL")

    else:
        score, missing = match_skills(user_skills, job_skills)
        suggestions = give_suggestions(score, missing)
        verdict = get_verdict(score)

        st.divider()

        # Tabs (ELITE FEATURE)
        tab1, tab2, tab3 = st.tabs(["📊 Overview", "🧠 Skills", "💡 Insights"])

        # ------------------ TAB 1 ------------------
        with tab1:
            st.markdown('<div class="section">Match Score</div>', unsafe_allow_html=True)
            st.progress(score / 100)
            st.write(f"### {score}% — {verdict}")

        # ------------------ TAB 2 ------------------
        with tab2:
            st.markdown('<div class="section">Your Skills</div>', unsafe_allow_html=True)
            st.markdown(f"<div class='box'>{', '.join(user_skills)}</div>", unsafe_allow_html=True)

            st.markdown('<div class="section">Job Skills</div>', unsafe_allow_html=True)
            st.markdown(f"<div class='box'>{', '.join(job_skills)}</div>", unsafe_allow_html=True)

            st.markdown('<div class="section">Missing Skills</div>', unsafe_allow_html=True)
            st.markdown(f"<div class='box'>{', '.join(missing) if missing else 'None 🎉'}</div>", unsafe_allow_html=True)

        # ------------------ TAB 3 ------------------
        with tab3:
            st.markdown('<div class="section">Suggestions</div>', unsafe_allow_html=True)
            for s in suggestions:
                st.write(f"- {s}")