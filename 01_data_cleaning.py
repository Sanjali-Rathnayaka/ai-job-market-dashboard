import pandas as pd
import json
import re

# Load JSON
with open(r"C:\Users\Sanjali\Desktop\ai_job_market_app\data\jobs_dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Convert to DataFrame
df = pd.DataFrame(data)

# Keep only important columns
df = df[[
    "company", "location", "positionName",
    "description", "salary", "jobType"
]]

# Salary cleaning function
def clean_salary(s):
    if not s:
        return None
    nums = re.findall(r"\d+", s.replace(",", ""))
    nums = list(map(int, nums))
    return sum(nums)/len(nums) if nums else None

df["salary_avg"] = df["salary"].apply(clean_salary)

# Job type cleaning: safely extract first element if list, else keep value
df["jobType"] = df["jobType"].apply(lambda x: x[0] if isinstance(x, list) and len(x) > 0 else x)

# Optional: replace empty strings or None with 'Unknown'
df["jobType"] = df["jobType"].fillna("Unknown")

# Save cleaned data
df.to_csv(r"C:\Users\Sanjali\Desktop\ai_job_market_app\data\cleaned_jobs.csv", index=False)
print("✅ Cleaned data saved successfully")
