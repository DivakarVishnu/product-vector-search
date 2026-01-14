import pandas as pd
import json
import mysql.connector
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("data/products.csv")

vectorizer = TfidfVectorizer(stop_words="english")
vectors = vectorizer.fit_transform(df["product_name"])

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="products_db"
)

cursor = conn.cursor()

query = """
INSERT INTO products_vectors (product_id, product_name, vector)
VALUES (%s, %s, %s)
"""

for i, row in df.iterrows():
    cursor.execute(query, (
        int(row["product_id"]),
        row["product_name"],
        json.dumps(vectors[i].toarray()[0].tolist())
    ))

conn.commit()
cursor.close()
conn.close()

print("✅ Embeddings stored")
