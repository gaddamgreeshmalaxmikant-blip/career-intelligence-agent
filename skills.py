def extract_skills(text):

    skill_database = [
        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "MySQL",
        "PostgreSQL",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "NLP",
        "Data Analysis",
        "Power BI",
        "Excel",
        "Git",
        "GitHub",
        "React",
        "JavaScript",
        "HTML",
        "CSS",
        "FastAPI",
        "Django",
        "Flask",
        "Docker",
        "Kubernetes",
        "AWS"
    ]

    found_skills = []

    text = text.lower()

    for skill in skill_database:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))