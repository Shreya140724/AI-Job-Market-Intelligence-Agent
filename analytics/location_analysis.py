import pandas as pd
from database.db_manager import get_connection

def location_skill_demand():

    conn = get_connection()
    df = pd.read_sql("SELECT location, extracted_skills FROM jobs", conn)
    conn.close()

    if df.empty:
        return None

    df = df.dropna()

    grouped = (
        df.assign(skill=df["extracted_skills"].str.split(", "))
          .explode("skill")
          .groupby(["location", "skill"])
          .size()
          .unstack(fill_value=0)
    )

    return grouped