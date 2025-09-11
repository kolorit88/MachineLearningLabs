import numpy as np
import os

print("1. Массив со значениями 1, 7, 13, 105:")
arr1 = np.array([1, 7, 13, 105])
print(arr1)
print(f"Размер памяти: {arr1.nbytes} байт")

# Сохранение и загрузка
np.savetxt('array1.txt', arr1)
np.save('array1.npy', arr1)

loaded_txt = np.loadtxt('array1.txt')
loaded_bin = np.load('array1.npy')
print("Загруженный из текстового файла:", loaded_txt)
print("Загруженный из бинарного файла:", loaded_bin)
print()

print("2. Массивы из 10 нулей, 10 единиц, 10 пятерок:")
zeros = np.zeros(10)
ones = np.ones(10)
fives = np.full(10, 5)
print("Нули:", zeros)
print("Единицы:", ones)
print("Пятерки:", fives)
print()

print("3. Массив четных чисел от 30 до 70:")
even_arr = np.arange(30, 71, 2)
print(even_arr)
print()

print("4. Массив из 10 элементов, равномерно распределенных между 5 и 50:")
uniform_arr = np.linspace(5, 50, 10)
print(uniform_arr)
print()

print("5. Массив 3x3x3 из случайных чисел от 1 до 100:")
np.random.seed(42)
random_3d = np.random.randint(1, 101, size=(3, 3, 3))
print(random_3d)
print()

print("6. Массив 3x4, заполненный значениями от 30 до 41:")
arr_3x4 = np.arange(30, 42).reshape(3, 4)
print(arr_3x4)
print()

print("7. Массив 10x10 с границами 1 и внутренностью 0:")
border_arr = np.ones((10, 10))
border_arr[1:-1, 1:-1] = 0
print(border_arr)
print()

print("8. Массив 5x5 с нулями и диагональю 1,2,3,4,5:")
diag_arr = np.zeros((5, 5))
np.fill_diagonal(diag_arr, [1, 2, 3, 4, 5])
print(diag_arr)
print()

print("9. Массив 4x4 в шахматном порядке с нулями на диагонали:")
chess = np.ones((4, 4), dtype=int)
chess[::2, ::2] = 0
chess[1::2, 1::2] = 0
np.fill_diagonal(chess, 0)
print(chess)
print()

print("10. Массив всех дней марта 2017 года:")
march_2017 = np.arange('2017-03-01', '2017-04-01', dtype='datetime64[D]')
print(march_2017)
print()

if os.path.exists('array1.txt'):
    os.remove('array1.txt')
if os.path.exists('array1.npy'):
    os.remove('array1.npy')