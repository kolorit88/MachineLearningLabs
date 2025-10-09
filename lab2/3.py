import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-3, 4, 400)
y = x*x - x - 6
plt.plot(x, y)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.scatter([-2, 3], [0, 0], color='red', zorder=5) # -2, 3
plt.show()