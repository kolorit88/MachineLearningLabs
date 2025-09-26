import pandas as pd

# Создание объекта Series
series = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
print("Исходный Series:")
print(series)
print()

# 1
value_4 = series['d']
print(f"1. Значение по индексу 'd': {value_4}")

# 2
value_2 = series.iloc[1]
print(f"2. Значение по неявному индексу 1: {value_2}")

# 3
series['f'] = 6
print(f"3. Series после добавления элемента:")
print(series)

# 4
slice_values = series['c':'e']
print(f"4. Срез значений 3, 4, 5:")
print(slice_values)

# 5
df = pd.DataFrame([[1, 2], [5, 3], [3.7, 4.8]], columns=['col1', 'col2'])
print(f"5. Исходный DataFrame:")
print(df)
print()

# 6
element_37 = df.iloc[2, 0]  # или df.loc[2, 'col1']
print(f"6. Элемент 3.7: {element_37}")

# 7
df.iloc[1, 1] = 9  # или df.loc[1, 'col2'] = 9
print(f"7. DataFrame после изменения элемента:")
print(df)
print()

# 8
rows_slice = df.iloc[1:3]  # или df.loc[1:2]
print(f"8. Строки с индексами 1 и 2:")
print(rows_slice)
print()

# 9
df['col3'] = df['col1'] * df['col2']
print(f"9. DataFrame после добавления столбца col3:")
print(df)