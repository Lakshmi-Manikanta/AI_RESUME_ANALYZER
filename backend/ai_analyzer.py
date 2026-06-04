import re

# Predefined skill database (can be expanded)
SKILL_DB = {
    "Programming": ["python", "java", "c", "c++", "javascript"],
    "Web Development": ["html", "css", "react", "node", "express"],
    "Database": ["mysql", "mongodb", "sql"],
    "Cloud & Tools": ["aws", "azure", "hadoop", "weka", "git"],
    "AI/ML": ["machine learning", "deep learning", "ai", "nlp"],
    "Core CS": ["operating system", "dbms", "computer networks", "dsa"]
}

def detect_skills(text: str):
    text = text.lower()
    detected_skills = []

    for category, skills in SKILL_DB.items():
        for skill in skills:
            if re.search(r"\b" + re.escape(skill) + r"\b", text):
                detected_skills.append(skill)

    return list(set(detected_skills))


def calculate_resume_score(skills_list):
    # Simple scoring logic (can be upgraded later)
    score = len(skills_list) * 5
    if score > 100:
        score = 100
    return score


def generate_analysis(text: str):
    skills = detect_skills(text)
    score = calculate_resume_score(skills)

    if score >= 80:
        level = "Excellent Resume"
        suggestion = "Your resume is strong. Add more projects and achievements for even better impact."
    elif score >= 50:
        level = "Good Resume"
        suggestion = "Add more technical skills and measurable achievements."
    else:
        level = "Needs Improvement"
        suggestion = "Include more skills, projects, and technical experience."

    return {
        "detected_skills": skills,
        "resume_score": score,
        "resume_level": level,
        "suggestion": suggestion
    }