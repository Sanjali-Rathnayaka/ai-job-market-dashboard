import pandas as pd
from collections import Counter

# Load cleaned job data
df = pd.read_csv(r"C:\Users\Sanjali\Desktop\ai_job_market_app\data\cleaned_jobs.csv")

# Define skills to look for
SKILLS = [
    "python", "java", "sql", "excel", "tableau",
    "machine learning", "deep learning", "nlp",
    "power bi", "r", "javascript", "html", "css"
]

# Function to extract skills from job descriptions
def extract_skills(text):
    text = str(text).lower()
    return [s for s in SKILLS if s in text]

# Apply skill extraction
df["skills"] = df["description"].apply(extract_skills)

# Count skill demand
skill_counter = Counter()
for skills in df["skills"]:
    skill_counter.update(skills)

# Save skill demand as CSV
skill_df = pd.DataFrame(
    skill_counter.items(), columns=["Skill", "Demand"]
).sort_values(by="Demand", ascending=False)

skill_df.to_csv(r"C:\Users\Sanjali\Desktop\ai_job_market_app\data\skill_demand.csv", index=False)
print("✅ Skill demand saved successfully")
