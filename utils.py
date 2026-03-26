import pdfplumber
import pandas as pd
import re

# Extract text from PDF
def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text


# Extract skills (Improved)
def extract_skills(text):
    skills_db = pd.read_csv("skills.csv", header=None)
    skills_list = skills_db[0].str.lower().tolist()
    
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    words = text.split()
    
    found_skills = set()
    
    # Single-word match
    for word in words:
        if word in skills_list:
            found_skills.add(word)
    
    # Multi-word match
    for skill in skills_list:
        if " " in skill and skill in text:
            found_skills.add(skill)
    
    return sorted(found_skills)


# Match skills
def match_skills(user_skills, job_skills):
    job_skills = [skill.lower() for skill in job_skills]
    
    match = set(user_skills) & set(job_skills)
    score = (len(match) / len(job_skills)) * 100 if job_skills else 0
    
    missing = set(job_skills) - set(user_skills)
    
    return round(score, 2), sorted(list(missing))


# Suggestions
def give_suggestions(score, missing):
    suggestions = []
    
    if score < 50:
        suggestions.append("Add more relevant technical skills to your resume")
    
    if missing:
        suggestions.append(f"Consider learning: {', '.join(missing)}")
    
    if score > 70:
        suggestions.append("Good match! You are well aligned with the job role")
    
    return suggestions


# Verdict system (NEW)
def get_verdict(score):
    if score >= 80:
        return "Excellent Match 🚀"
    elif score >= 60:
        return "Good Match 👍"
    elif score >= 40:
        return "Average Match ⚠️"
    else:
        return "Low Match ❌"