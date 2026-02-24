import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from database.db_manager import get_connection

SKILL_LIST = [
    "python", "sql", "machine learning", "deep learning",
    "nlp", "tensorflow", "pytorch", "aws", "azure",
    "power bi", "tableau", "statistics", "spark",
    "data analysis", "pandas", "numpy"
]

def update_skills():

    conn = get_connection()
    df = pd.read_sql("SELECT id, description FROM jobs", conn)

    if df.empty:
        return

    vectorizer = TfidfVectorizer(
        vocabulary=SKILL_LIST,
        lowercase=True
    )

    tfidf_matrix = vectorizer.fit_transform(df["description"])

    feature_names = vectorizer.get_feature_names_out()

    for i, row in df.iterrows():
        job_id = row["id"]
        scores = tfidf_matrix[i].toarray()[0]

        extracted = [
            feature_names[j]
            for j, score in enumerate(scores)
            if score > 0
        ]

        conn.execute(
            "UPDATE jobs SET extracted_skills=? WHERE id=?",
            (", ".join(extracted), job_id)
        )

    conn.commit()
    conn.close()