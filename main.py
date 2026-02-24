from database.db_manager import init_db
from ingestion.real_job_ingestor import ingest_real_jobs
from nlp.skill_extractor import update_skills
from agent.decision_engine import skill_gap_analysis

if __name__ == "__main__":

    print("Initializing database...")
    init_db()

    print("Ingesting job data...")
    ingest_real_jobs()

    print("Extracting skills...")
    update_skills()

    print("Analyzing skill gap...")
    recommendations = skill_gap_analysis()

    print("\nRecommended skills to learn:")
    for skill, demand in recommendations:
        print(f"{skill} (Demand Score: {demand})")
