import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv(r'C:\Users\anits-csm\Downloads\archive (1)\netflix_titles.csv')

# Clean missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df = df.dropna()

print("Data cleaned! Remaining rows:", df.shape[0])

# Chart 1 - Movies vs TV Shows
plt.figure(figsize=(6,4))
sns.countplot(x='type', data=df, hue='type', legend=False, palette='Set2')
plt.title('Movies vs TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig(r'C:\Users\anits-csm\Desktop\KIRAN\chart1_movies_vs_tvshows.png')
plt.show()
print("Chart 1 done!")

# Chart 2 - Top 10 Countries
plt.figure(figsize=(10,5))
top_countries = df['country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index, hue=top_countries.index, legend=False, palette='coolwarm')
plt.title('Top 10 Countries on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig(r'C:\Users\anits-csm\Desktop\KIRAN\chart2_top_countries.png')
plt.show()
print("Chart 2 done!")
# Chart 3 - Content added per year
df['date_added'] = pd.to_datetime(df['date_added'].str.strip())
df['year_added'] = df['date_added'].dt.year

plt.figure(figsize=(12,5))
year_counts = df['year_added'].value_counts().sort_index()
sns.lineplot(x=year_counts.index, y=year_counts.values, marker='o', color='red')
plt.title('Netflix Content Added Per Year')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.tight_layout()
plt.savefig(r'C:\Users\anits-csm\Desktop\KIRAN\chart3_content_per_year.png')
plt.show()
print("Chart 3 done!")
# Chart 4 - Top 10 Genres
plt.figure(figsize=(10,5))
genres = df['listed_in'].str.split(', ').explode()
top_genres = genres.value_counts().head(10)
sns.barplot(x=top_genres.values, y=top_genres.index, hue=top_genres.index, legend=False, palette='viridis')
plt.title('Top 10 Genres on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Genre')
plt.tight_layout()
plt.savefig(r'C:\Users\anits-csm\Desktop\KIRAN\chart4_top_genres.png')
plt.show()
print("Chart 4 done!")
