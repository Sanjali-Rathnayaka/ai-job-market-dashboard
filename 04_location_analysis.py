import pandas as pd

df = pd.read_csv("data/cleaned_jobs.csv")

location_counts = df["location"].value_counts().head(10)
location_counts.to_csv("data/location_demand.csv")
