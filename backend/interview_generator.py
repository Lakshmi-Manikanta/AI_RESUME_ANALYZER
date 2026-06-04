def generate_interview_questions(skills):
    # Default question bank for skills
    question_bank = {
        "python": [
            "What are Python decorators?",
            "Explain list vs tuple in Python.",
            "What is OOP in Python?"
        ],
        "java": [
            "Explain JVM and JDK.",
            "What is inheritance in Java?",
            "Difference between interface and abstract class?"
        ],
        "javascript": [
            "What is closure in JavaScript?",
            "Explain event loop in JS.",
            "Difference between var, let, and const?"
        ],
        "react": [
            "What are React hooks?",
            "Explain useEffect hook.",
            "What is virtual DOM?"
        ],
        "node": [
            "What is Node.js?",
            "Explain event-driven architecture in Node.",
            "What is Express.js?"
        ],
        "html": [
            "What is semantic HTML?",
            "Difference between div and span?"
        ],
        "css": [
            "What is Flexbox?",
            "Difference between Flexbox and Grid?"
        ],
        "mongodb": [
            "What is NoSQL?",
            "Difference between MongoDB and MySQL?"
        ],
        "dsa": [
            "Explain time complexity.",
            "What is Big O notation?",
            "Difference between stack and queue?"
        ]
    }

    questions = []

    # Generate questions based on detected skills
    for skill in skills:
        skill_lower = skill.lower()
        if skill_lower in question_bank:
            questions.extend(question_bank[skill_lower])

    # If no matching skills found
    if not questions:
        questions = [
            "Tell me about yourself.",
            "Explain your final year project.",
            "What are your strengths and weaknesses?"
        ]

    return questions[:10]  # Limit to 10 questions