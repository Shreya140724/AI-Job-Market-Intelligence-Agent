import streamlit as st
import pandas as pd
import sqlite3

from analytics.skill_network import get_skill_cooccurrence
from analytics.location_analysis import location_skill_demand
from analytics.trend_analyzer import get_skill_trends
from agent.decision_engine import skill_gap_analysis
from agent.resume_matcher import extract_text_from_pdf, extract_resume_skills, compute_match_score


# -----------------------
# Page Config
# -----------------------
st.set_page_config(page_title="AI Job Market Intelligence Agent", layout="wide")

st.title("🚀 AI Job Market Intelligence Agent")

# -----------------------
# Resume Upload Section
# -----------------------
st.markdown("---")
st.subheader("📄 Resume Match Analysis")

uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])

if uploaded_file is not None:

    resume_text = extract_text_from_pdf(uploaded_file)
    resume_skills = extract_resume_skills(resume_text)

    match_score, detected_skills, missing_skills = compute_match_score(resume_skills)

    st.success(f"🎯 Your AI Job Readiness Score: {match_score}%")

    st.write("### ✅ Skills Detected in Resume")
    st.write(detected_skills)

    st.write("### ❌ Missing High-Demand Skills")
    if missing_skills:
        missing_df = pd.DataFrame(missing_skills, columns=["Skill", "Market Demand %"])
        st.dataframe(missing_df)
    else:
        st.success("You cover all high-demand skills!")
        
# -----------------------
# Load Data
# -----------------------
conn = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM jobs", conn)
conn.close()

st.subheader("📊 Dataset Overview")
st.write("Total Jobs:", len(df))

if df.empty:
    st.warning("No job data available. Run main.py first.")
    st.stop()


# -----------------------
# Show Raw Data
# -----------------------
with st.expander("View Raw Job Data"):
    st.dataframe(df)


# -----------------------
# Top Skill Demand %
# -----------------------
st.subheader("🔥 Top 10 Skill Demand (%)")

skill_counts = (
    df["extracted_skills"]
    .dropna()
    .str.get_dummies(sep=", ")
    .sum()
)

skill_percent = (skill_counts / len(df)) * 100

top_skills = skill_percent.sort_values(ascending=False).head(10)

st.bar_chart(top_skills)


# -----------------------
# Skill Gap Recommendation
# -----------------------
st.subheader("🎯 Recommended Skills To Learn")

gap_recommendations = skill_gap_analysis()

if gap_recommendations:
    gap_df = pd.DataFrame(gap_recommendations, columns=["Skill", "Demand %"])
    st.dataframe(gap_df)
else:
    st.success("No skill gaps detected. You match current market demand!")


# -----------------------
# Skill Co-occurrence
# -----------------------
st.subheader("🔗 Skill Co-Occurrence Matrix")

co_matrix = get_skill_cooccurrence()

if co_matrix is not None:
    st.dataframe(co_matrix)
else:
    st.info("Not enough data for co-occurrence analysis.")


# -----------------------
# Location-wise Skill Demand
# -----------------------
st.subheader("🌍 Location-wise Skill Demand")

location_matrix = location_skill_demand()

if location_matrix is not None:
    st.dataframe(location_matrix)
else:
    st.info("Location data not available.")


# -----------------------
# Footer
# -----------------------
st.markdown("---")
st.caption("AI-driven Job Market Intelligence & Skill Gap Analyzer")