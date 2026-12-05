import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv('data/cleaned_dataset.csv')

# Display dataset info
print("Dataset Shape:", data.shape)
print("\nColumns:\n", data.columns)
print("\nFirst 5 Rows:\n", data.head())

# -------------------------------
# LEVEL 2 - TASK 1: RATINGS ANALYSIS
# ------------------------------- 

print("\n===== Ratings Analysis =====")

# Average Rating
avg_rating = data['aggregate_rating'].mean()
print("Average Rating:", round(avg_rating,2))

# Most Common Rating
most_common_rating = data['aggregate_rating'].mode()[0]
print("Most Common Rating:", most_common_rating)

# Average Votes
avg_votes = data['votes'].mean()
print("Average Votes:", round(avg_votes,2))

# Rating Distribution
rating_distribution = data['aggregate_rating'].value_counts().sort_index()
print("\nRating Distribution:\n", rating_distribution)

# -------------------------------
# Rating Distribution Graph
# -------------------------------

plt.figure(figsize=(10,6))
sns.histplot(data['aggregate_rating'], bins=20, kde=True)
plt.title('Rating Distribution')
plt.xlabel('Aggregate Rating')
plt.ylabel('Count')
plt.savefig('output/rating_distribution.png')
plt.close()

# -------------------------------
# Votes vs Rating
# -------------------------------

plt.figure(figsize=(12,6))

rating_votes = data.groupby('aggregate_rating')['votes'].mean()

rating_votes.plot(marker='o')

plt.title('Average Votes by Rating')
plt.xlabel('Aggregate Rating')
plt.ylabel('Average Votes')

plt.savefig('output/votes_vs_rating.png')
plt.close()

# -------------------------------
# LEVEL 2 - TASK 2: CUISINE ANALYSIS
# -------------------------------

print("\n===== Cuisine Analysis =====")

# Split cuisines
data['cuisines'] = data['cuisines'].fillna('Unknown')
cuisine_series = data['cuisines'].str.split(', ').explode()

# Most common cuisines
top_cuisines = cuisine_series.value_counts().head(10)
print("\nTop 10 Cuisines:\n", top_cuisines)
plt.figure(figsize=(12,6))
top_cuisines.plot(kind='bar')
plt.title('Top 10 Most Common Cuisines')
plt.xlabel('Cuisine')
plt.ylabel('Count')
plt.savefig('output/top_cuisines.png')
plt.close()

# Split cuisines properly
cuisine_data = data.copy()
cuisine_data['cuisines'] = cuisine_data['cuisines'].str.split(',')
cuisine_data = cuisine_data.explode('cuisines')
cuisine_data['cuisines'] = cuisine_data['cuisines'].str.strip()
# Now calculate rating
cuisine_rating = cuisine_data.groupby('cuisines')['aggregate_rating'].mean().sort_values(ascending=False).head(10)
print("\nTop Cuisine Ratings:\n", cuisine_rating)

plt.figure(figsize=(12,6))
cuisine_rating.plot(kind='bar')
plt.title('Top Cuisine vs Average Rating')
plt.xlabel('Cuisine')
plt.ylabel('Average Rating')
plt.savefig('output/cuisine_rating.png')
plt.close()

# -------------------------------
# LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS
# -------------------------------

print("\n===== Geographic Analysis =====")

# Top cities by restaurant count
top_cities = data['city'].value_counts().head(10)
print("\nTop Cities:\n", top_cities)
plt.figure(figsize=(12,6))
top_cities.plot(kind='bar')
plt.title('Top 10 Cities with Most Restaurants')
plt.xlabel('City')
plt.ylabel('Number of Restaurants')
plt.savefig('output/top_cities.png')
plt.close()

plt.figure(figsize=(10,6))

plt.scatter(
    data['longitude'],
    data['latitude'],
    alpha=0.5
)

plt.title('Restaurant Locations')
plt.xlabel('Longitude')
plt.ylabel('Latitude')

plt.savefig('output/restaurant_locations.png')
plt.close()

# -------------------------------
# LEVEL 2 - TASK 4: RESTAURANT CHAINS
# -------------------------------

print("\n===== Restaurant Chains Analysis =====")

# Find restaurant chains
restaurant_chains = data['restaurant_name'].value_counts()

# Filter chains (more than 1 outlet)
chains = restaurant_chains[restaurant_chains > 1].head(10)
print("\nTop Restaurant Chains:\n", chains)
plt.figure(figsize=(12,6))
chains.plot(kind='bar')
plt.title('Top Restaurant Chains')
plt.xlabel('Restaurant Name')
plt.ylabel('Number of Outlets')
plt.savefig('output/top_restaurant_chains.png')
plt.close()

chain_ratings = data[data['restaurant_name'].isin(chains.index)]
avg_chain_rating = chain_ratings.groupby('restaurant_name')['aggregate_rating'].mean().sort_values(ascending=False)
print("\nChain Ratings:\n", avg_chain_rating)

plt.figure(figsize=(12,6))

cuisine_rating.sort_values().plot(kind='barh')

plt.title('Top Cuisine vs Average Rating')
plt.xlabel('Average Rating')
plt.ylabel('Cuisine')

plt.savefig('output/cuisine_rating.png')
plt.close()

# -------------------------------
# EXPORT CLEANED DATA FOR POWER BI
# -------------------------------

print("\nExporting Processed Dataset...")

data.to_csv('output/level2_processed_data.csv', index=False)

print("Level 2 Dataset Exported Successfully")