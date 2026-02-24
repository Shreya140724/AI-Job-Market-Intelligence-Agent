import pandas as pd
from database.db_manager import insert_job


# ----------------------------
# AI / ML Role Keywords
# ----------------------------
AI_KEYWORDS = [
    "data",
    "machine learning",
    "ml",
    "ai",
    "scientist",
    "analyst",
    "deep learning",
    "nlp"
]


# ----------------------------
# Location Normalization
# ----------------------------
def normalize_location(city, state):

    city = str(city).strip()
    state = str(state).strip()

    raw_location = f"{city}, {state}".strip(", ")

    loc = raw_location.lower()

    # Bengaluru cluster normalization
    if "bangalore" in loc or "bengaluru" in loc:
        return "Bengaluru, Karnataka"

    # Delhi normalization
    if "delhi" in loc:
        return "Delhi, India"

    # Mumbai normalization
    if "mumbai" in loc:
        return "Mumbai, Maharashtra"

    # Chennai normalization
    if "chennai" in loc:
        return "Chennai, Tamil Nadu"

    # Hyderabad normalization
    if "hyderabad" in loc:
        return "Hyderabad, Telangana"

    # Fallback to raw
    return raw_location


# ----------------------------
# Main Ingestion Function
# ----------------------------
def ingest_real_jobs():

    print("Loading dataset...")

    try:
        df = pd.read_csv("data/LinkedIn_Jobs_Data_India.csv")
    except Exception as e:
        print("Failed to load dataset:", e)
        return

    print("Total rows in dataset:", len(df))
    print("Columns detected:", list(df.columns))

    inserted_count = 0
    filtered_count = 0

    for _, row in df.iterrows():

        title = str(row.get("Title", "")).strip()
        description = str(row.get("Description", "")).strip()

        if title == "" or description == "":
            continue

        # ----------------------------
        # AI Role Filtering
        # ----------------------------
        if not any(keyword in title.lower() for keyword in AI_KEYWORDS):
            filtered_count += 1
            continue

        company = str(row.get("CompanyName", "")).strip()

        city = row.get("City", "")
        state = row.get("State", "")

        location = normalize_location(city, state)

        insert_job(title, company, location, description)
        inserted_count += 1

    print(f"Inserted {inserted_count} AI/ML related jobs.")
    print(f"Filtered out {filtered_count} non-AI jobs.")
    print("Ingestion completed successfully.")