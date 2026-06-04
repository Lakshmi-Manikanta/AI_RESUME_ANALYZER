def generate_questions(skills):
    question_bank = {
        "python": [
            "Explain the difference between list and tuple in Python.",
            "What is OOP in Python?",
            "Explain decorators in Python."
        ],
        "java": [
            "Explain JVM, JRE, and JDK.",
            "What is the difference between abstract class and interface?",
            "Explain exception handling in Java."
        ],
        "html": [
            "What is semantic HTML?",
            "Difference between div and span?",
            "Explain HTML5 features."
        ],
        "css": [
            "What is Flexbox?",
            "Difference between class and id selectors?",
            "Explain CSS Box Model."
        ],
        "javascript": [
            "What is closure in JavaScript?",
            "Difference between var, let, and const?",
            "Explain promises in JavaScript."
        ],
        "react": [
            "What are React hooks?",
            "Difference between state and props?",
            "Explain virtual DOM."
        ],
        "node": [
            "What is Node.js?",
            "Explain event-driven architecture in Node.js.",
            "What is Express.js?"
        ],
        "dbms": [
            "What is normalization?",
            "Explain ACID properties.",
            "Difference between SQL and NoSQL?"
        ],
        "machine learning": [
            "What is supervised vs unsupervised learning?",
            "Explain overfitting and underfitting.",
            "What is model evaluation?"
        ],
        "dsa": [
            "Explain time and space complexity.",
            "What is a binary search tree?",
            "Difference between stack and queue?"
        ]
    }

    generated_questions = []

    for skill in skills:
        skill_lower = skill.lower()
        if skill_lower in question_bank:
            generated_questions.extend(question_bank[skill_lower][:2])  # 2 per skill

    # Limit total questions
    return list(set(generated_questions))[:10]