import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = [["Вжик", "Zipper the Fly", "fly", "0.7"],
        ["Гайка", "Gadget Hackwrench", "mouse", None],
        ["Дейл", "Dale", "chipmunk", "1"],
        ["Рокфор", "Monterey Jack", "mouse", "0.8"],
        ["Чип", "Chip", "chipmunk", "0.2"],
        ]

df = pd.DataFrame(data, columns=['ru_name', 'en_name', 'class', 'cheer'])

df['cheer'] = pd.to_numeric(df['cheer'], errors='coerce')

print(df)

print(f"\n2. Число строк в датафрейме: {len(df)}")

non_null_count = df['cheer'].notna().sum()
print(f"3. Число заполненных ячеек в столбце cheer: {non_null_count}")

value = df.iloc[2, 1]
print(f"4. Значение в 3-й строке, 2-м столбце: '{value}'")

df1 = df.iloc[1:4, 0:3]
print("\n5. Подмножество df1:")
print(df1)

print("\n6. Столбцы уже имеют правильные названия")

df['logcheer'] = np.log(df['cheer'])
print("\n7. logcheer:")
print(df)

value_counts = df['class'].value_counts()
x = value_counts.index
y = value_counts.values

plt.figure(figsize=(10, 6))
plt.bar(x, y, color=['skyblue', 'lightgreen', 'lightcoral'])
plt.title('(class)')
plt.xlabel('Вид героя')
plt.ylabel('Количество')
plt.grid(axis='y', alpha=0.3)

for i, v in enumerate(y):
    plt.text(i, v + 0.05, str(v), ha='center', va='bottom')

plt.tight_layout()
plt.show()

print(f"\n8. Уникальные значения class: {x}")
print(f"Частоты: {y}")