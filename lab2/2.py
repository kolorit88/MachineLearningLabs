import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(10, 10))

x = np.linspace(0, 4, 50)
xp = [0.02, 0.55, 1.16, 1.69, 2.31, 2.84, 3.45, 3.98]
xp2 = [0.03, 0.65, 1.35, 1.97, 2.65, 3.35, 3.99]
fp = [3.85, 3.45, 3.45, 3.25, 3.10, 3.5, 3.0, 2.90]
fp2 = [0.95, 0.80, 0.45, 0.80, 1.05, 1.30, 1.45]

y1 = np.interp(x, xp, fp)
y2 = np.interp(x, xp2, fp2)

plt.plot(x, y1, 'b-', linewidth=3, label='1')
plt.plot(x, y2, 'r-', linewidth=3, label='2')

np.random.seed(1)
x_scatter = np.linspace(0, 4, 50)
y_scatter = np.random.uniform(1, 3, len(x_scatter))
plt.scatter(x_scatter, y_scatter, color='white', edgecolors='black', marker='o', s=50, zorder=5)

plt.gca().yaxis.set_major_locator(plt.MultipleLocator(1.0))
plt.gca().yaxis.set_minor_locator(plt.MultipleLocator(0.25))

plt.gca().xaxis.set_major_locator(plt.MultipleLocator(1.0))
plt.gca().xaxis.set_minor_locator(plt.MultipleLocator(0.25))
plt.gca().xaxis.set_minor_formatter(plt.FormatStrFormatter('%.2f'))

plt.grid(True, which='major', linestyle='-', alpha=0.7)
plt.grid(True, which='minor', linestyle='--', alpha=0.4)

plt.xlabel('Подпись оси OX')
plt.ylabel('Подпись оси OY')
plt.title('Элементы изображения')
plt.legend()

plt.xlim(0, 4)
plt.ylim(0, 4)

plt.show()