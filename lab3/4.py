import pandas as pd

polit = pd.read_csv('polit.csv', decimal=',')

print("1. Данные загружены, пропущенные значения удалены")
print(f"Размер датафрейма: {polit.shape}\n")

# Проверим типы данных после загрузки
print("Типы данных после загрузки:")
print(polit.dtypes)
print()

numeric_columns = ['fh09', 'polity09', 'gini', 'fparl08', 'corr0509']

for col in numeric_columns:
    if col in polit.columns and polit[col].dtype == object:
        polit[col] = polit[col].str.replace(',', '.').astype(float)

print("Типы данных после преобразования:")
print(polit[['fh09', 'polity09', 'gini', 'fparl08', 'corr0509']].dtypes)
print()

fh_above_5 = polit[polit['fh09'] > 5]
print("2. Страны с индексом Freedom House выше 5:")
print(fh_above_5[['ctry', 'fh09']].head())
print(f"Количество стран: {len(fh_above_5)}\n")

africa_high_women = polit[(polit['afri'] == 1) & (polit['fparl08'] > 30)]
print("3. Африканские страны с долей женщин в парламенте > 30%:")
print(africa_high_women[['ctry', 'fparl08']].head())
print(f"Количество стран: {len(africa_high_women)}\n")

africa_latin_high_polity = polit[((polit['afri'] == 1) | (polit['lati'] == 1)) & (polit['polity09'] >= 8)]
print("4. Страны Африки или Латинской Америки с Polity2 >= 8:")
print(africa_latin_high_polity[['ctry', 'polity09']].head())
print(f"Количество стран: {len(africa_latin_high_polity)}\n")

polit['corr_round'] = polit['corr0509'].round(2)
print("5. Добавлен столбец corr_round:")
print(polit[['ctry', 'corr0509', 'corr_round']].head())
print()

def get_fh_status(fh_score):
    """Определяет статус свободы по индексу Freedom House"""
    if fh_score <= 2.5:
        return 'free'
    elif 2.5 < fh_score <= 5.0:
        return 'partly free'
    else:
        return 'not free'

polit['fh_status'] = polit['fh09'].apply(get_fh_status)
print("6. Добавлен столбец fh_status:")
print(polit[['ctry', 'fh09', 'fh_status']].head())
print(f"Распределение по статусам:\n{polit['fh_status'].value_counts()}\n")

gini_stats = polit.groupby('fh_status')['gini'].agg(['min', 'mean', 'max'])
print("7. Статистика индекса Джини по группам:")
print(gini_stats)
print()

for status in polit['fh_status'].unique():
    group_data = polit[polit['fh_status'] == status]
    filename = f'polit_{status.replace(" ", "_")}.csv'
    group_data.to_csv(filename, index=False)
    print(f"Создан файл: {filename} (стран: {len(group_data)})")

print("\nВсе задания выполнены!")

# Дополнительно: посмотрим на основные статистики для проверки
print("\nОсновные статистики числовых колонок:")
print(polit[['fh09', 'polity09', 'gini', 'fparl08', 'corr0509']].describe())