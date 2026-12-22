
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# --------------------------------
# 1. LOAD DATASET
# --------------------------------

df = pd.read_csv(
    "dataset/spam.csv",
    encoding="latin-1"
)

print("Original Dataset Shape:", df.shape)

# --------------------------------
# 2. DATA PREPROCESSING
# --------------------------------

df = df[["v1", "v2"]]

df.columns = ["Category", "Message"]

df.dropna(inplace=True)

df.drop_duplicates(inplace=True)

df["Category"] = df["Category"].str.lower().str.strip()

df["Message"] = df["Message"].astype(str)

# Convert labels into numerical values
df["Category"] = df["Category"].map({
    "ham": 0,
    "spam": 1
})

df.dropna(subset=["Category"], inplace=True)

print("\nCleaned Dataset Shape:", df.shape)

print("\nCategory Distribution:")
print(df["Category"].value_counts())

# --------------------------------
# 3. SPLIT FEATURES AND TARGET
# --------------------------------

X = df["Message"]
y = df["Category"].astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# --------------------------------
# 4. CREATE ML PIPELINE
# --------------------------------

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            max_features=5000
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])

# --------------------------------
# 5. TRAIN MODEL
# --------------------------------

print("\nTraining model...")

model.fit(X_train, y_train)

print("Model training completed!")

# --------------------------------
# 6. PREDICTION
# --------------------------------

y_pred = model.predict(X_test)

# --------------------------------
# 7. MODEL EVALUATION
# --------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Ham", "Spam"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))

# --------------------------------
# 8. SAVE TRAINED MODEL
# --------------------------------

os.makedirs("model", exist_ok=True)

joblib.dump(
    model,
    "model/spam_classifier.pkl"
)

print("\nModel saved successfully!")

print("Location: model/spam_classifier.pkl")
