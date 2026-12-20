
import pandas as pd

# Load dataset
df = pd.read_csv(
    "dataset/spam.csv",
    encoding="latin-1"
)

# Keep only useful columns
df = df[["v1", "v2"]]

# Rename columns
df.columns = ["Category", "Message"]

# Remove missing values
df = df.dropna()

# Remove duplicate messages
df = df.drop_duplicates()

# Convert category to lowercase
df["Category"] = df["Category"].str.lower().str.strip()

# Display dataset information
print("Dataset cleaned successfully!")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nCategory distribution:")
print(df["Category"].value_counts())

# Save cleaned dataset
df.to_csv("dataset/cleaned_spam.csv", index=False)

print("\nCleaned dataset saved successfully!")
