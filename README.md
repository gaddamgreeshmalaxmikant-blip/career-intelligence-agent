# 🚀 Career Intelligence Agent

## 🌟 Overview

Career Intelligence Agent is an AI-powered career guidance platform that helps students understand their placement readiness, identify skill gaps, and receive personalized recommendations to achieve their career goals.

Instead of relying on generic advice, the platform analyzes a student's **Resume**, **GitHub Profile**, **Target Role**, and **Target Company** to generate actionable career insights.

---

## ❓ Problem Statement

Many students face challenges such as:

* Not knowing if they are placement-ready
* Uncertainty about required industry skills
* Difficulty identifying skill gaps
* Lack of personalized learning roadmaps
* Confusion about which projects to build for their target role

As a result, students often spend time learning the wrong skills or building irrelevant projects.

---

## 💡 Solution

Career Intelligence Agent acts as a personalized career mentor by:

* Extracting skills from resumes
* Analyzing GitHub profiles
* Comparing skills against industry requirements
* Evaluating readiness for specific companies
* Generating learning roadmaps
* Recommending relevant projects

---

## ✨ Features

### 📄 Resume Analysis

* Upload PDF resumes
* Automatically extract technical skills
* Identify strengths and weaknesses

### 🐙 GitHub Profile Analysis

* Analyze public repositories
* Detect technologies and programming languages used
* Incorporate GitHub activity into career assessment

### 🎯 Career Readiness Score

* Evaluate readiness for selected career roles
* Compare existing skills with industry expectations

### 🏢 Company Readiness Score

Supports company-specific evaluation for:

* Accenture
* Capgemini
* Infosys
* TCS

### 🔍 Skill Gap Analysis

* Identify missing skills
* Highlight improvement areas

### 🗺️ Personalized Learning Roadmap

* Generate step-by-step learning plans
* Prioritize skills based on career goals

### 🚀 Project Recommendations

Receive project suggestions aligned with:

* Software Engineering
* Data Analysis
* AI Engineering
* Frontend Development

### 🪸 Coral Integration

Leverages Coral capabilities to provide enhanced intelligence and contextual recommendations.

---

## 🏗️ System Architecture

```text
Resume PDF
     │
     ▼
Skill Extraction Engine
     │
     ├─────────────► GitHub Analyzer
     │
     ├─────────────► Coral Intelligence Layer
     │
     ▼
Career Intelligence Engine
     │
     ├─────────────► Career Readiness Score
     ├─────────────► Company Readiness Score
     ├─────────────► Skill Gap Analysis
     ├─────────────► Learning Roadmap
     └─────────────► Project Recommendations
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* PyMuPDF

### Frontend

* HTML
* CSS
* JavaScript

### APIs & Services

* GitHub API
* Coral

### Version Control

* Git
* GitHub

---

## 📸 Screenshots

### Home Page

Add screenshot here:

```markdown
![Home Page](screenshots/home.png)
```

### Analysis Results

Add screenshot here:

```markdown
![Results](screenshots/result.png)
```

---

## 🚀 How to Run Locally

### Clone Repository

```bash
git clone https://github.com/gaddamgreeshmalaxmikant-blip/career-intelligence-agent.git
```

### Navigate to Project

```bash
cd career-intelligence-agent
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Backend

```bash
python -m uvicorn app:app --reload
```

### Open Frontend

Open:

```text
frontend/index.html
```

in your browser.

---

## 🎬 Demo Workflow

1. Upload Resume
2. Enter GitHub Username
3. Select Career Role
4. Select Target Company
5. Click Analyze

The system generates:

* Career Readiness Score
* Company Readiness Score
* Matching Skills
* Missing Skills
* Personalized Roadmap
* Recommended Projects

---

## 🔮 Future Scope

* AI-powered resume feedback
* Interview preparation assistant
* Job recommendation engine
* Industry trend analysis
* Personalized certification suggestions
* Real-time skill demand tracking

---

## 🎯 Impact

Career Intelligence Agent helps students make informed career decisions, bridge skill gaps, and become industry-ready through personalized, data-driven guidance.

By combining resume analysis, GitHub insights, and Coral-powered intelligence, the platform transforms career planning from guesswork into a structured growth journey.

---

## 👩‍💻 Developer

Greeshma Gaddam

Built for the WeMakeDevs Coral Hackathon 🚀
