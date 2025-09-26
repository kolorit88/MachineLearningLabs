import pandas as pd

df_vg = pd.read_csv('vgsales.csv')
print("1. Доступные платформы:", df_vg['Platform'].unique())

df_meta = pd.read_csv('metacritic_games.csv')
df_merged = df_vg.merge(df_meta[['name', 'platform', 'rating', 'metascore']],
                        left_on=['Name', 'Platform'],
                        right_on=['name', 'platform'],
                        how='left').drop(['name', 'platform'], axis=1)
df_merged.rename(columns={'metascore': 'metacritic_rating'}, inplace=True)

m_rated = df_merged[(df_merged['rating'] == 'M') & (df_merged['Year'] >= 2012)]
print("\n3. Игры с рейтингом M с 2012 года:")
print(m_rated[['Name', 'Year', 'rating']].to_string(index=False))

print("\n4. Описательные статистики:")
print(m_rated.describe())

genre_counts = df_vg['Genre'].value_counts()
vowels = set('aeiou')
filtered_genres = {
    genre: count for genre, count in genre_counts.items()
    if len([v for v in set(genre.lower()) if v in vowels]) >= 3
}
print("\n5. Жанры с ≥3 гласными:")
for genre, count in filtered_genres.items():
    print(f"{genre} - {count}")


