import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

df = pd.read_csv("clean_dataset.csv")

# Create target column based on your actual data types
def assign_wellness(row):
    score = 0
    score += row["Stress_Level"]        # already a number (0–5)
    score += row["Financial_Stress"]    # already a number (0–5)
    score += {"Good": 0, "Average": 1, "Poor": 2}.get(row["Sleep_Quality"], 1)
    score += 0 if row["Anxiety_Score"] <= 1 else 1 if row["Anxiety_Score"] == 2 else 2
    score += 0 if row["Depression_Score"] <= 1 else 1 if row["Depression_Score"] == 2 else 2

    if score <= 5:
        return "Low"
    elif score <= 10:
        return "Moderate"
    else:
        return "High"

df["Wellness_Level"] = df.apply(assign_wellness, axis=1)

print("Wellness level distribution:")
print(df["Wellness_Level"].value_counts())

# Encode Sleep_Quality (only categorical column)
sleep_enc = LabelEncoder()
df["Sleep_Quality"] = sleep_enc.fit_transform(df["Sleep_Quality"])

features = ["Stress_Level", "Financial_Stress", "Sleep_Quality", "Anxiety_Score", "Depression_Score"]
X = df[features]
y = df["Wellness_Level"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("\nModel Performance:")
print(classification_report(y_test, model.predict(X_test)))

# Save model and encoder
joblib.dump(model, "mindcheck_model.pkl")
joblib.dump(sleep_enc, "sleep_enc.pkl")

print("Model and encoder saved!")