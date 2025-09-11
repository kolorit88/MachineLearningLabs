import numpy as np


def solve_linear_system():
    print("Введите коэффициенты системы через пробел:")
    print("Формат: a11 a12 b1 a21 a22 b2")

    try:
        data = input().split()
        if len(data) != 6:
            print("Ошибка: нужно ввести 6 чисел!")
            return

        a11, a12, b1, a21, a22, b2 = map(float, data)

        A = np.array([[a11, a12],
                      [a21, a22]])
        B = np.array([b1, b2])

        det = np.linalg.det(A)

        print(f"\nМатрица коэффициентов:\n{A}")
        print(f"Вектор правой части: {B}")
        print(f"Определитель матрицы: {det:.6f}")

        if abs(det) < 1e-10:
            print("\nСистема не имеет единственного решения!")
        else:
            solution = np.linalg.solve(A, B)
            print(f"\nРешение:")
            print(f"x = {solution[0]:.6f}")
            print(f"y = {solution[1]:.6f}")

    except ValueError:
        print("Ошибка: введите числовые значения!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    solve_linear_system()