# 🚀 AI Job Market Intelligence & Resume Match Engine

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-TF--IDF-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![NLP](https://img.shields.io/badge/NLP-TFIDF-green)
![Status](https://img.shields.io/badge/Status-Active-success)

------------------------------------------------------------------------

## 📌 Project Overview

An AI-powered system that analyzes real job market data, extracts
high-demand skills, and computes a personalized resume match score using
market-weighted intelligence.

This system bridges real hiring data with intelligent career
recommendations.

------------------------------------------------------------------------

## 📂 Table of Contents

-   [Project Overview](#-project-overview)
-   [Key Features](#-key-features)
-   [System Architecture](#-system-architecture)
-   [Project Structure](#-project-structure)
-   [Tech Stack](#-tech-stack)
-   [Installation](#-installation)
-   [Usage](#-usage)
-   [Resume Match Formula](#-resume-match-score-formula)
-   [Use Cases](#-use-cases)
-   [Future Enhancements](#-future-enhancements)
-   [Author](#-author)

------------------------------------------------------------------------

## 🎯 Key Features

### 1️⃣ Real Job Market Analysis

-   Ingests 900+ real job postings
-   Filters AI/ML-related roles
-   Extracts skills using TF-IDF
-   Computes skill demand percentages

### 2️⃣ Skill Co-Occurrence Matrix

-   Identifies skill bundles required together
-   Reveals hiring patterns
-   Enables bundle-based learning insights

### 3️⃣ Location-wise Skill Demand

-   Normalizes geo data
-   Aggregates metro-level demand
-   Shows regional hiring trends

### 4️⃣ Resume Match Engine

-   Upload resume (PDF)
-   Extract skills automatically
-   Compute weighted match score
-   Identify missing high-demand skills

------------------------------------------------------------------------

## 🧠 System Architecture

    Dataset (CSV)
        ↓
    AI Role Filtering
        ↓
    SQLite Database
        ↓
    TF-IDF Skill Extraction
        ↓
    Market Demand Analysis (%)
        ↓
    Skill Gap & Match Engine
        ↓
    Streamlit Dashboard

------------------------------------------------------------------------

## 📊 Demo Screenshots

### 🔥 Dashboard Overview
![Dashboard Overview](demo/UI.jpg)

### 📈 Skill Demand Analysis
![Skill Demand](demo/skill.jpg)


### 🎯 Resume Match Score
![Resume Match](demo/Resume.jpg)
![Skill Detected according to Resume](demo/R2.jpg)

> 📌 Add your screenshots inside a `demo/` folder in the repository.

------------------------------------------------------------------------

## 📈 Intelligence Components

- TF-IDF weighted skill extraction
- Market demand normalization (%)
- Skill co-occurrence matrix
- Location normalization layer
- Market-weighted resume scoring
- Personalized gap recommendations
  
------------------------------------------------------------------------

## 🗂 Project Structure

    AI_Job_Agent/
    │
    ├── ingestion/
    │   └── real_job_ingestor.py
    │
    ├── analytics/
    │   ├── trend_analyzer.py
    │   ├── skill_network.py
    │   └── location_analysis.py
    │
    ├── agent/
    │   ├── decision_engine.py
    │   └── resume_matcher.py
    │
    ├── dashboard/
    │   └── app.py
    │
    ├── database/
    │   └── db_manager.py
    │
    ├── data/
    │   └── LinkedIn_Jobs_Data_India.csv
    │
    └── main.py

------------------------------------------------------------------------

## 🛠 Tech Stack

-   Python 3.10+
-   Pandas
-   Scikit-learn (TF-IDF)
-   SQLite
-   Streamlit
-   PyMuPDF

------------------------------------------------------------------------

## ⚙️ Installation

### 1️⃣ Create Environment

``` bash
conda create -n ai_job_agent python=3.10
conda activate ai_job_agent
pip install -r requirements.txt
```

### 2️⃣ Add Dataset

Place Kaggle dataset inside:

    data/jobs_raw.csv

------------------------------------------------------------------------

## 🚀 Usage

### 3️⃣ Ingest Jobs

``` bash
python main.py
```

### 4️⃣ Launch Dashboard

``` bash
python -m streamlit run dashboard/app.py
```

------------------------------------------------------------------------

## 🧮 Resume Match Score Formula

    Match Score =
    (Sum of Market Weights for Matched Skills)
    ------------------------------------------ × 100
    (Total Market Skill Weight)

Skills are weighted by real hiring demand --- not simple keyword
matching.

------------------------------------------------------------------------

## 🎓 Use Cases

-   Identify most demanded AI skills
-   Discover required skill combinations
-   Analyze regional hiring demand
-   Evaluate resume-market alignment
-   Get personalized learning recommendations

------------------------------------------------------------------------


## 📌 Why This Project Matters

Most job analytics projects only scrape data.

This system:

✔ Uses NLP \
✔ Performs demand-weighted intelligence \
✔ Personalizes results \
✔ Provides actionable career recommendations 

It bridges market data with individual skill evaluation.

------------------------------------------------------------------------


## 🔮 Future Enhancements

-   Sentence-transformer embeddings for semantic matching
-   Skill growth trend analysis over time
-   Automated resume improvement suggestions

------------------------------------------------------------------------

## 👩‍💻 Author

**Shreya Sidabache**\
AI/ML Engineer
