import pandas as pd
from pymongo import MongoClient

client = MongoClient(
    "mongodb+srv://sweetup2018_db_user:Facejimin%40123@cluster0.ltzxdw8.mongodb.net/?appName=Cluster0"
)

db = client.mindcheck
collection = db.responses

df = pd.read_csv("clean_dataset.csv")

collection.insert_many(df.to_dict("records"))

print("✅ Clean dataset loaded into MongoDB Atlas successfully")
