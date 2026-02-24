import pandas as pd
from database.db_manager import get_connection

def get_skill_trends():

    conn = get_connection()
    df = pd.read_sql("SELECT extracted_skills FROM jobs", conn)
    conn.close()

    if df.empty:
        return {}

    skill_counts = (
        df["extracted_skills"]
        .dropna()
        .str.get_dummies(sep=", ")
        .sum()
        .sort_values(ascending=False)
    )

    total_jobs = len(df)

    demand_score = (skill_counts / total_jobs) * 100

    return demand_score.to_dict()