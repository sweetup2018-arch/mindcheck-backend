import pandas as pd

df = pd.read_csv("cloud computing dataset.csv")

print("Original Columns:", df.columns)


selected_columns = [
    "Age",
    "Gender",
    "Stress_Level",
    "Anxiety_Score",
    "Depression_Score",
    "Sleep_Quality",
    "Social_Support",
    "Substance_Use",
    "Counseling_Service_Use",
    "Financial_Stress"
]

df = df[selected_columns]


df = df[(df["Age"] >= 18) & (df["Age"] <= 25)]


df.to_csv("clean_dataset.csv", index=False)

print("Clean dataset created successfully")
