from fastapi import FastAPI, UploadFile, File
import fitz
import requests
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import json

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
    return {"message": "Career Intelligence Agent API"}


# -----------------------------
# GET ROLES
# -----------------------------
@app.get("/roles")
def get_roles():
    return {"roles": list(JOB_ROLES.keys())}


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
async def career_analysis(file: UploadFile = File(...), role: str = "Data Analyst"):
    pdf_bytes = await file.read()
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    student_skills = extract_skills(text)
    required_skills = JOB_ROLES.get(role, [])
    matching_skills = [skill for skill in student_skills if skill in required_skills]
    missing_skills = [skill for skill in required_skills if skill not in student_skills]
    score = 0
    if len(required_skills) > 0:
        score = int((len(matching_skills) / len(required_skills)) * 100)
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
async def career_analysis_github(file: UploadFile = File(...), role: str = "Data Analyst", github_username: str = ""):
    pdf_bytes = await file.read()
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    resume_skills = extract_skills(text)
    github_skills = []
    if github_username:
        github_skills = get_github_languages(github_username)
    combined_skills = list(set(resume_skills + github_skills))
    required_skills = JOB_ROLES.get(role, [])
    matching_skills = [skill for skill in combined_skills if skill in required_skills]
    missing_skills = [skill for skill in required_skills if skill not in combined_skills]
    score = 0
    if required_skills:
        score = int(len(matching_skills) / len(required_skills) * 100)
    recommendations = get_recommendations(missing_skills)
    roadmap = generate_roadmap(missing_skills)
    project_recommendations = get_project_recommendations(role)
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
async def company_readiness(file: UploadFile = File(...), company: str = "Capgemini"):
    pdf_bytes = await file.read()
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    student_skills = extract_skills(text)
    required_skills = COMPANIES.get(company, [])
    matching_skills = [skill for skill in student_skills if skill in required_skills]
    missing_skills = [skill for skill in required_skills if skill not in student_skills]
    score = 0
    if required_skills:
        score = int(len(matching_skills) / len(required_skills) * 100)
    return {
        "company": company,
        "readiness_score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }


# -----------------------------
# TEST CORAL CONNECTION
# -----------------------------
@app.get("/test-coral")
async def test_coral():
    try:
        result = subprocess.run(
            ["coral", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return {
            "coral_installed": True,
            "version": result.stdout.strip(),
            "status": "ready",
            "message": "Coral is working! 🪸"
        }
    except FileNotFoundError:
        return {
            "coral_installed": False,
            "error": "Coral not found. Please install Coral first."
        }
    except Exception as e:
        return {
            "coral_installed": False,
            "error": str(e)
        }


# -----------------------------
# API TEST ENDPOINT (WORKING)
# -----------------------------
@app.get("/api/test")
async def api_test():
    return {
        "status": "online",
        "message": "Career Intelligence Agent API is running!",
        "coral_installed": True,
        "available_roles": list(JOB_ROLES.keys()),
        "available_companies": list(COMPANIES.keys())
    }


# -----------------------------
# GITHUB SKILLS ANALYSIS (DIRECT API - WORKING)
# -----------------------------
@app.get("/api/github-skills")
async def get_github_skills(github_username: str):
    try:
        url = f"https://api.github.com/users/{github_username}/repos?per_page=100&sort=updated"
        response = requests.get(url, timeout=30)

        if response.status_code == 404:
            return {"success": False, "error": f"GitHub user '{github_username}' not found"}
        if response.status_code != 200:
            return {"success": False, "error": f"GitHub API error: {response.status_code}"}

        repos = response.json()
        languages = set()
        for repo in repos:
            if repo.get("language"):
                languages.add(repo["language"])

        return {
            "success": True,
            "username": github_username,
            "skills": list(languages),
            "total_skills": len(languages),
            "repos_analyzed": len(repos)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


# -----------------------------
# CAREER MATCH ANALYSIS (WORKING)
# -----------------------------
@app.get("/api/career-match")
async def career_match(github_username: str, target_role: str = "Software Engineer"):
    try:
        url = f"https://api.github.com/users/{github_username}/repos?per_page=100"
        response = requests.get(url, timeout=30)

        if response.status_code != 200:
            return {"success": False, "error": "Could not fetch GitHub data. Check username."}

        repos = response.json()
        languages = set()
        for repo in repos:
            if repo.get("language"):
                languages.add(repo["language"])

        github_skills = list(languages)
        required_skills = JOB_ROLES.get(target_role, [])
        matching_skills = [skill for skill in github_skills if skill in required_skills]
        missing_skills = [skill for skill in required_skills if skill not in github_skills]

        if required_skills:
            score = int((len(matching_skills) / len(required_skills)) * 100)
        else:
            score = 0

        return {
            "success": True,
            "github_username": github_username,
            "target_role": target_role,
            "github_skills": github_skills,
            "required_skills": required_skills,
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "readiness_score": score,
            "recommendations": get_recommendations(missing_skills),
            "roadmap": generate_roadmap(missing_skills),
            "projects": get_project_recommendations(target_role),
            "repos_analyzed": len(repos)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


# -----------------------------
# COMPANY MATCH ANALYSIS (WORKING)
# -----------------------------
@app.get("/api/company-match")
async def company_match(github_username: str, company: str = "Accenture"):
    try:
        url = f"https://api.github.com/users/{github_username}/repos?per_page=100"
        response = requests.get(url, timeout=30)

        if response.status_code != 200:
            return {"success": False, "error": "Could not fetch GitHub data"}

        repos = response.json()
        languages = set()
        for repo in repos:
            if repo.get("language"):
                languages.add(repo["language"])

        github_skills = list(languages)
        required_skills = COMPANIES.get(company, [])
        matching_skills = [skill for skill in github_skills if skill in required_skills]
        missing_skills = [skill for skill in required_skills if skill not in github_skills]

        if required_skills:
            score = int((len(matching_skills) / len(required_skills)) * 100)
        else:
            score = 0

        return {
            "success": True,
            "github_username": github_username,
            "company": company,
            "readiness_score": score,
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "github_skills": github_skills
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


# -----------------------------
# CORAL-POWERED GITHUB ANALYSIS
# -----------------------------
@app.get("/coral-analyze")
async def coral_analyze(github_username: str):
    try:
        query = f"""
        SELECT DISTINCT language
        FROM github.repositories 
        WHERE owner = '{github_username}'
        AND language IS NOT NULL
        LIMIT 20
        """

        result = subprocess.run(
            ["coral", "sql", "--format", "json", query],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode != 0:
            return {"success": False, "error": f"Coral query failed: {result.stderr}"}

        if not result.stdout or result.stdout.strip() == "":
            return {"success": False, "error": "No data returned from Coral"}

        skills_data = json.loads(result.stdout)
        github_skills = list(set([item['language'] for item in skills_data if item.get('language')]))

        best_role = None
        best_score = 0
        for role_name, required_skills in JOB_ROLES.items():
            matching = [skill for skill in github_skills if skill in required_skills]
            if required_skills and len(required_skills) > 0:
                score = int((len(matching) / len(required_skills)) * 100)
                if score > best_score:
                    best_score = score
                    best_role = role_name

        return {
            "success": True,
            "github_username": github_username,
            "skills_found": github_skills,
            "total_skills": len(github_skills),
            "best_matching_role": best_role if best_role else "None",
            "match_score": best_score,
            "coral_powered": True
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)