import numpy as np

print("1. Общие элементы двух массивов:")
arr1 = np.array([0, 10, 20, 40, 60])
arr2 = np.array([10, 30, 40])
common = np.intersect1d(arr1, arr2)
print(f"Общие элементы: {common}")
print()

print("2. Уникальные элементы массива:")
arr2_1 = np.array([10, 10, 20, 20, 30, 30])
arr2_2 = np.array([[1, 1], [2, 3]])
unique1 = np.unique(arr2_1)
unique2 = np.unique(arr2_2)
print(f"Массив {arr2_1} -> уникальные: {unique1}")
print(f"Массив:\n{arr2_2} -> уникальные: {unique2}")
print()

print("3. Уникальные элементы и их частоты:")
arr3 = np.array([10, 10, 20, 10, 20, 20, 20, 30, 30, 50, 40, 40])
unique_elements, counts = np.unique(arr3, return_counts=True)
print(f"Массив: {arr3}")
print(f"Уникальные элементы: {unique_elements}")
print(f"Частоты: {counts}")
print()

print("4. Повторение массива:")
arr4 = np.array([1, 2, 3, 4])
print("1 повторение:", np.tile(arr4, 1))
print("2 повторения:", np.tile(arr4, 2))
print("3 повторения:", np.tile(arr4, 3))
print()

print("5. Удаление значений NaN:")
arr5_1 = np.array([200., 300., np.nan, np.nan, np.nan, 700.])
arr5_2 = np.array([[1., 2., 3.], [np.nan, 0., np.nan], [6., 7., np.nan]])
clean1 = arr5_1[~np.isnan(arr5_1)]
clean2 = arr5_2[~np.isnan(arr5_2)]
print(f"Массив {arr5_1} -> без NaN: {clean1}")
print(f"Массив:\n{arr5_2} -> без NaN: {clean2}")
print()

print("6. K наименьших значений:")
arr6 = np.array([1., 7., 8., 2., 0.1, 3., 15., 2.5])
k = 4
smallest = np.partition(arr6, k)[:k]
smallest_sorted = np.sort(smallest)
print(f"Массив: {arr6}")
print(f"{k} наименьших значений: {smallest_sorted}")
print()

print("7. Ближайший элемент к числу:")
arr7 = np.array([0.5, 1.8, 2.1, 3.5, 4.87, 5.13, 6.49])
target = 3.09066280756759
closest = arr7[np.argmin(np.abs(arr7 - target))]
print(f"Массив: {arr7}")
print(f"Целевое значение: {target}")
print(f"Ближайший элемент: {closest}")
print()

print("8. Поэлементное объединение строк:")
arr8_1 = np.array(['Python', 'PHP'])
arr8_2 = np.array(['Java', 'C++'])
combined = np.char.add(np.char.add(arr8_1, ' '), arr8_2)
print(f"Массив 1: {arr8_1}")
print(f"Массив 2: {arr8_2}")
print(f"Результат: {combined}")
print()

print("9. Частота буквы 'P' в строках:")
arr9 = np.array(['Python', 'PHP', 'JS', ' examples', 'html'])

p_counts = np.char.count(arr9, 'P')
print(f"Массив: {arr9}")
print(f"Количество 'P': {p_counts}")
print()

print("10. Корни полиномов:")
# a. x^2 - 4x + 7
coeffs_a = np.array([1, -4, 7])
roots_a = np.roots(coeffs_a)
print(f"a. x^2 - 4x + 7 = 0")
print(f"   Коэффициенты: {coeffs_a}")
print(f"   Корни: {roots_a}")

# b. x^4 - 11x^3 + 9x^2 + 11x - 10
coeffs_b = np.array([1, -11, 9, 11, -10])
roots_b = np.roots(coeffs_b)
print(f"b. x^4 - 11x^3 + 9x^2 + 11x - 10 = 0")
print(f"   Коэффициенты: {coeffs_b}")
print(f"   Корни: {roots_b}")