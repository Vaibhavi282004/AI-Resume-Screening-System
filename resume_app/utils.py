import pdfplumber
import re

# List of common technical skills
SKILLS = [
    "Python", "Django", "SQL", "HTML", "CSS",
    "JavaScript", "React", "Bootstrap",
    "Machine Learning", "Deep Learning",
    "Data Science", "Git", "GitHub",
    "REST API", "MySQL", "SQLite",
    "C", "C++", "Java",
    "AWS", "Docker", "Flask",
    "Pandas", "NumPy", "TensorFlow",
    "Scikit-learn"
]


def extract_text(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_skills(text):
    found = []

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text, re.IGNORECASE):
            found.append(skill)

    return sorted(list(set(found)))


def match_skills(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(job_description)

    matched = []

    missing = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing


def calculate_ats_score(matched, required):

    if len(required) == 0:
        return 0

    return round((len(matched) / len(required)) * 100)


def generate_recommendations(missing):

    recommendations = []

    for skill in missing:
        recommendations.append(f"Add {skill} to your resume if you have experience.")

    return recommendations