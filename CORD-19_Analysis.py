# Part1: Data loading and Basic Exploration

import pandas as pd

# Load the dataset
df = pd.read_csv("metadata.csv")

# Display the first few rows of the dataframe
print("\nThis are the first 5 rows of the dataset\n", df.head())

# DataFrame dimensions
print("\nDataset dimensions (rows, columns)\n:", df.shape)
print("\nInformation about the dataset:\n", df.info())

# Data types
print("\nColumn data types:\n",df.dtypes)

# Check missing values
print("\nMissing values per column:\n",df.isnull().sum())

# Basic statistics for numeric columns
print("\nBasic statistics for numeric columns:\n", df.describe())


# Part2: Data Cleaning and Preparation

# identifing columns with missing values
print("\nColumns with missing values:\n", df.columns[df.isnull().any()])
# Handling missing values by filling with 'Unknown' for categorical and median for numerical
for column in df.columns:
    if df[column].dtype == 'object':
        df[column] = df[column].fillna('Unknown')
    else:
        df[column] = df[column].fillna(df[column].median())
print("\nMissing values after handling:\n", df.isnull().sum())
#cleaning the dataset further by removing duplicates
df = df.drop_duplicates()
print("\nDataset dimensions after removing duplicates (rows, columns):\n", df.shape)
# Converting 'publish_time' to datetime format
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
# Extract year
df['year'] = df['publish_time'].dt.year
# Create abstract word count column
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

#further cleaning
# Drop columns with too many missing values (example: 80% missing)
threshold = 0.8 * len(df)
df_clean = df.dropna(axis=1, thresh=threshold)

# Optionally drop rows missing important fields (title, abstract)
df_clean = df_clean.dropna(subset=['title', 'abstract'], how='any')
print("\nCleaned dataset dimensions:", df_clean.shape)


# Part3: Data Analysis and Visualization
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Count papers by year
year_counts = df_clean['year'].value_counts().sort_index()
plt.figure(figsize=(8, 5))
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

# Top journals
top_journals = df_clean['journal'].value_counts().head(10)
plt.figure(figsize=(10, 6))
top_journals.plot(kind='bar')
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Journal")
plt.ylabel("Count")
plt.show()

# Word frequency in titles
titles = " ".join(df_clean['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)

plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Most Frequent Words in Titles")
plt.show()

# Distribution of paper counts by source_x
plt.figure(figsize=(10, 6))
df_clean['source_x'].value_counts().head(10).plot(kind='bar')
plt.title("Top Sources of Papers")
plt.xlabel("Source")
plt.ylabel("Count")
plt.show()