import pandas as pd
from database.db_manager import get_connection

def get_skill_cooccurrence():

    conn = get_connection()
    df = pd.read_sql("SELECT extracted_skills FROM jobs", conn)
    conn.close()

    if df.empty:
        return None

    skill_matrix = df["extracted_skills"].dropna().str.get_dummies(sep=", ")

    co_matrix = skill_matrix.T.dot(skill_matrix)

    return co_matrix