from fastapi import FastAPI, UploadFile, File
import fitz
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# SKILL EXTRACTION
# -----------------------------
def extract_skills(text):

    text = text.lower()

    skill_database = [
        "python",
        "java",
        "sql",
        "mysql",
        "postgresql",
        "excel",
        "power bi",
        "powerbi",
        "git",
        "github",
        "react",
        "javascript",
        "html",
        "css",
        "fastapi",
        "django",
        "flask",
        "docker",
        "kubernetes",
        "aws",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "nlp",
        "statistics",
        "data analysis"
    ]

    found_skills = []

    for skill in skill_database:

        if skill in text:
            found_skills.append(skill.title())

    return list(set(found_skills))


# -----------------------------
# JOB ROLES
# -----------------------------
JOB_ROLES = {
    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Data Analysis",
        "Statistics"
    ],

    "Software Engineer": [
        "Python",
        "Java",
        "Git",
        "SQL"
    ],

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "NLP"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git"
    ]
}
# -----------------------------
# COMPANY REQUIREMENTS
# -----------------------------
COMPANIES = {

    "Capgemini": [
        "Python",
        "SQL",
        "Git",
        "Communication"
    ],

    "TCS": [
        "Java",
        "SQL",
        "Problem Solving"
    ],

    "Infosys": [
        "Python",
        "SQL",
        "Git"
    ],

    "Accenture": [
        "Python",
        "Java",
        "SQL",
        "Git"
    ]
}

# -----------------------------
# RECOMMENDATIONS
# -----------------------------
def get_recommendations(missing_skills):

    recommendations = {
        "Excel": "Learn Pivot Tables and Excel formulas",
        "Power BI": "Build a dashboard project using Power BI",
        "Statistics": "Study descriptive statistics and probability",
        "SQL": "Practice joins, group by, and subqueries",
        "Machine Learning": "Complete a beginner ML project",
        "Deep Learning": "Build an image classification project",
        "Git": "Learn Git branching and GitHub workflow",
        "React": "Build a responsive React portfolio"
    }

    result = []

    for skill in missing_skills:
        if skill in recommendations:
            result.append(recommendations[skill])

    return result


# -----------------------------
# ROADMAP
# -----------------------------
def generate_roadmap(missing_skills):

    roadmap = []

    for i, skill in enumerate(missing_skills[:4], start=1):
        roadmap.append(f"Week {i}: Learn {skill}")

    return roadmap
def get_project_recommendations(role):

    projects = {

        "Software Engineer": [
            "Student Management System",
            "Expense Tracker",
            "Library Management System"
        ],

        "Data Analyst": [
            "Sales Dashboard in Power BI",
            "Netflix Data Analysis",
            "Student Performance Analysis"
        ],

        "AI Engineer": [
            "Movie Recommendation System",
            "Spam Email Classifier",
            "Image Classification Project"
        ],

        "Frontend Developer": [
            "Portfolio Website",
            "E-Commerce Landing Page",
            "Weather App using React"
        ]
    }

    return projects.get(role, [])
# -----------------------------
# GITHUB LANGUAGES HELPER
# -----------------------------
def get_github_languages(username):

    user_url = f"https://api.github.com/users/{username}"

    user_data = requests.get(user_url).json()

    repos_url = user_data.get("repos_url", "")

    repos_data = requests.get(repos_url, timeout=10).json()

    languages = set()

    for repo in repos_data:

        if repo.get("language"):
            languages.add(repo["language"])

    return list(languages)


# -----------------------------
# HOME
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Career Intelligence Agent API"
    }


# -----------------------------
# GET ROLES
# -----------------------------
@app.get("/roles")
def get_roles():
    return {
        "roles": list(JOB_ROLES.keys())
    }


# -----------------------------
# UPLOAD RESUME
# -----------------------------
@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    pdf_bytes = await file.read()

    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    skills = extract_skills(text)

    return {
        "filename": file.filename,
        "skills": skills,
        "total_skills_found": len(skills)
    }


# -----------------------------
# CAREER ANALYSIS
# -----------------------------
@app.post("/career-analysis")
async def career_analysis(
    file: UploadFile = File(...),
    role: str = "Data Analyst"
):

    pdf_bytes = await file.read()

    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    student_skills = extract_skills(text)

    required_skills = JOB_ROLES.get(role, [])

    matching_skills = [
        skill for skill in student_skills
        if skill in required_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in student_skills
    ]

    score = 0

    if len(required_skills) > 0:
        score = int(
            (len(matching_skills) / len(required_skills))
            * 100
        )

    recommendations = get_recommendations(missing_skills)

    roadmap = generate_roadmap(missing_skills)

    return {
        "target_role": role,
        "career_readiness_score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations,
        "roadmap": roadmap
    }
@app.get("/github-analysis/{username}")
def github_analysis(username: str):

    user_url = f"https://api.github.com/users/{username}"

    user_data = requests.get(user_url).json()

    repos_url = user_data.get("repos_url", "")

    repos_data = requests.get(repos_url).json()

    languages = set()

    total_stars = 0

    for repo in repos_data:

        if repo.get("language"):
            languages.add(repo["language"])

        total_stars += repo.get("stargazers_count", 0)

    return {
        "username": username,
        "public_repositories": user_data.get("public_repos", 0),
        "followers": user_data.get("followers", 0),
        "total_stars": total_stars,
        "languages_used": list(languages)
    }
# -----------------------------
# CAREER ANALYSIS + GITHUB
# -----------------------------
@app.post("/career-analysis-github")
async def career_analysis_github(
    file: UploadFile = File(...),
    role: str = "Data Analyst",
    github_username: str = ""
):

    pdf_bytes = await file.read()

    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    resume_skills = extract_skills(text)

    github_skills = []

    if github_username:
        github_skills = get_github_languages(
            github_username
        )

    combined_skills = list(
        set(resume_skills + github_skills)
    )

    required_skills = JOB_ROLES.get(role, [])

    matching_skills = [
        skill
        for skill in combined_skills
        if skill in required_skills
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill not in combined_skills
    ]

    score = 0

    if required_skills:
        score = int(
            len(matching_skills)
            /
            len(required_skills)
            * 100
        )

    recommendations = get_recommendations(
        missing_skills
    )

    roadmap = generate_roadmap(
        missing_skills
    )
    project_recommendations = get_project_recommendations(
        role
    )

    return {
        "target_role": role,
        "resume_skills": resume_skills,
        "github_skills": github_skills,
        "combined_skills": combined_skills,
        "career_readiness_score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations,
        "roadmap": roadmap,
        "project_recommendations": project_recommendations
    }
@app.post("/debug-resume")
async def debug_resume(file: UploadFile = File(...)):

    pdf_bytes = await file.read()

    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    return {
        "characters_extracted": len(text),
        "first_1000_characters": text[:1000]
    }
# -----------------------------
# COMPANY READINESS
# -----------------------------
@app.post("/company-readiness")
async def company_readiness(
    file: UploadFile = File(...),
    company: str = "Capgemini"
):

    pdf_bytes = await file.read()

    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    student_skills = extract_skills(text)

    required_skills = COMPANIES.get(company, [])

    matching_skills = [
        skill
        for skill in student_skills
        if skill in required_skills
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill not in student_skills
    ]

    score = 0

    if required_skills:
        score = int(
            len(matching_skills)
            /
            len(required_skills)
            * 100
        )

    return {
        "company": company,
        "readiness_score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }