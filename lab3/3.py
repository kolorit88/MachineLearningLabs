import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('la-crimes-sample.csv')

print("2. Размерность данных:")
print(f"Строк: {df.shape[0]}, Столбцов: {df.shape[1]}")
print()

print("3. Названия столбцов и типы данных:")
print(df.dtypes)
print()

print("4. Количество уникальных значений:")
print(df.nunique())
print()

print("5. Пропущенные значения:")
print(df.isnull().sum())
print()

print("6. Распределение по полу жертв:")
sex_distribution = df['Victim Sex'].value_counts()
print(sex_distribution)

if sex_distribution.get('F', 0) > sex_distribution.get('M', 0):
    print("женщины чаще оказываются жертвами")
else:
    print(" мужчины чаще оказываются жертвами")
print()

print("7. 10 самых распространенных преступлений:")
top_crimes = df['Crime Code Description'].value_counts().head(10)
print(top_crimes)

plt.figure(figsize=(12, 8))
top_crimes.plot(kind='barh')
plt.title('10 самых распространенных преступлений в Лос-Анджелесе')
plt.xlabel('Количество случаев')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

print("8. Преступления по полу жертв:")

female_crimes = df[df['Victim Sex'] == 'F']['Crime Code Description'].value_counts().head(10)
print("Топ-10 преступлений против женщин:")
print(female_crimes)

male_crimes = df[df['Victim Sex'] == 'M']['Crime Code Description'].value_counts().head(10)
print("\nТоп-10 преступлений против мужчин:")
print(male_crimes)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

female_crimes.head(10).plot(kind='barh', ax=ax1, color='pink')
ax1.set_title('Топ-10 преступлений против женщин')
ax1.set_xlabel('Количество случаев')

male_crimes.head(10).plot(kind='barh', ax=ax2, color='lightblue')
ax2.set_title('Топ-10 преступлений против мужчин')
ax2.set_xlabel('Количество случаев')

plt.tight_layout()
plt.show()

print("9. Распределение по происхождению жертв:")
descent_distribution = df['Victim Descent'].value_counts()
print(descent_distribution)

plt.figure(figsize=(10, 6))
descent_distribution.plot(kind='bar')
plt.title('Распределение преступлений по происхождению жертв')
plt.xlabel('Происхождение')
plt.ylabel('Количество случаев')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("10. Районы по количеству преступлений:")
area_crimes = df['Area Name'].value_counts().sort_values(ascending=False)
print(area_crimes)

plt.figure(figsize=(12, 8))
area_crimes.plot(kind='bar')
plt.title('Количество преступлений по районам Лос-Анджелеса')
plt.xlabel('Район')
plt.ylabel('Количество преступлений')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
