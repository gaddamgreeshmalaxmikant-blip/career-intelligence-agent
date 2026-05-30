import pandas as pd

def get_job_roles():
    df = pd.read_csv("../datasets/jobs.csv")
    return df

def get_skills_for_role(role):
    df = pd.read_csv("../datasets/jobs.csv")

    role_data = df[df["Role"] == role]

    if role_data.empty:
        return []

    skills = role_data.iloc[0]["Skills"]
    return [skill.strip() for skill in skills.split(",")]