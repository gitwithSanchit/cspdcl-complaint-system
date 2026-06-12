import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

# Load dataset
df = pd.read_csv("train_data.csv")

X = df["description"]
y_category = df["category"]
y_priority = df["priority"]

# ---- CATEGORY MODEL (trained on full data) ----
category_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
    ("clf", LogisticRegression(max_iter=1000))
])
category_model.fit(X, y_category)

# ---- PRIORITY MODEL (trained on full data) ----
priority_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
    ("clf", LogisticRegression(max_iter=1000))
])
priority_model.fit(X, y_priority)

# Save both models
joblib.dump(category_model, "category_model.pkl")
joblib.dump(priority_model, "priority_model.pkl")

print("✅ Models trained on full dataset and saved: category_model.pkl, priority_model.pkl")

# Quick sanity check with a few new examples
test_examples = [
    "transformer fire near my house urgent",
    "no electricity since morning in our colony",
    "I got a very high electricity bill this month",
    "my meter is not working properly",
    "want to apply for new connection for my shop"
]

print("\n=== SANITY CHECK ON NEW EXAMPLES ===")
for text in test_examples:
    cat = category_model.predict([text])[0]
    pri = priority_model.predict([text])[0]
    print(f"'{text}'\n  → category: {cat}, priority: {pri}\n")