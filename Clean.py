# Netflix Dataset Cleaning & EDA
# Author: [Hamza Amjad]
# Portfolio Project: Data Cleaning, Analysis & Visualization

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# 1. Load Dataset
# ---------------------------
df = pd.read_csv("netflix_titles.csv")

# Quick look at the dataset
print("First 10 rows:\n", df.head(10))
print("\nLast 10 rows:\n", df.tail(10))
print("\nDataset Info:\n")
print(df.info())
print("\nDataset Shape:", df.shape)

# ---------------------------
# 2. Handle Missing Values
# ---------------------------

# Director: fill missing with "Unknown"
df['director'].fillna("Unknown", inplace=True)

# Cast: fill missing with "Unknown"
df['cast'].fillna("Unknown", inplace=True)

# Country: fill missing with most common value (United States)
df['country'].fillna("United States", inplace=True)

# Date Added: drop rows with null (only 10 rows, negligible)
df.dropna(subset=['date_added'], inplace=True)

# Rating: drop rows with null (4 rows)
df.dropna(subset=['rating'], inplace=True)

# Duration: drop rows with null (3 rows)
df.dropna(subset=['duration'], inplace=True)

# Check if any null values remain
print("\nNull values after cleaning:\n", df.isnull().sum())

# ---------------------------
# 3. Check for Duplicates
# ---------------------------
print("\nDuplicate values count:\n", df.duplicated().value_counts())
# If duplicates existed, we could use df.drop_duplicates(inplace=True)

# ---------------------------
# 4. Insights & Analysis
# ---------------------------

# Top 10 directors (ignore "Unknown")
top_directors = df[df['director'] != "Unknown"]['director'].value_counts().head(10)
print("\nTop 10 Directors (ignoring Unknown):\n", top_directors)

# Top 20 countries
top_countries = df['country'].value_counts().head(20)
print("\nTop 20 Countries:\n", top_countries)

# Release year trends (first 20 years)
year_trends = df['release_year'].value_counts().sort_index().head(20)
print("\nRelease Year Trends (first 20 years):\n", year_trends)



# ---------------------------
# 5. Save the cleaned dataset
# ---------------------------

df.to_csv("correct_formatted_netflix_data.csv", index=False)


# ---------------------------
# 6. Visualization
# ---------------------------

# Top 10 directors bar chart
plt.figure(figsize=(12,6))
top_directors.plot(kind='bar', color='skyblue')
plt.title("Top 10 Directors (ignoring Unknown)")
plt.xlabel("Director")
plt.ylabel("Number of Shows")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
