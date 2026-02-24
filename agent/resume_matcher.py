import fitz  # PyMuPDF
import re
import sqlite3
import pandas as pd
from analytics.trend_analyzer import get_skill_trends


# Same vocabulary used in skill extraction
SKILL_LIST = [
    "python", "sql", "machine learning", "deep learning",
    "nlp", "tensorflow", "pytorch", "aws", "azure",
    "power bi", "tableau", "statistics", "spark",
    "data analysis", "pandas", "numpy"
]


# ---------------------------
# Extract text from PDF
# ---------------------------
def extract_text_from_pdf(uploaded_file):

    text = ""

    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()

    return text.lower()


# ---------------------------
# Extract skills from resume text
# ---------------------------
def extract_resume_skills(text):

    found_skills = []

    for skill in SKILL_LIST:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)

    return list(set(found_skills))


# ---------------------------
# Compute Match Score
# ---------------------------
def compute_match_score(resume_skills):

    market_trends = get_skill_trends()

    if not market_trends:
        return 0, [], []

    total_market_weight = sum(market_trends.values())

    matched_weight = 0
    missing_high_demand = []

    for skill, demand in market_trends.items():

        if skill in resume_skills:
            matched_weight += demand
        else:
            if demand > 5:  # threshold for high demand
                missing_high_demand.append((skill, round(demand, 2)))

    match_score = (matched_weight / total_market_weight) * 100

    missing_high_demand.sort(key=lambda x: x[1], reverse=True)

    return round(match_score, 2), resume_skills, missing_high_demand[:10]