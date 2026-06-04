import re

# Simple skill database (can expand later)
SKILL_DATABASE = [
    "python", "java", "c", "javascript", "react", "node",
    "express", "mongodb", "mysql", "aws", "azure",
    "hadoop", "weka", "dsa", "dbms", "html", "css",
    "computer networks", "operating system"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILL_DATABASE:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found_skills.append(skill)

    return list(set(found_skills))


def calculate_ats_score(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matching_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = list(set(job_skills) - set(resume_skills))

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = int((len(matching_skills) / len(job_skills)) * 100)

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }