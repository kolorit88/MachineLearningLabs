import numpy as np
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 6))

x = np.linspace(-10, 10, 1000)
y = np.log(x**2 + 1) / np.log(1 + np.tan(1/(1 + np.sin(x)**2))) * np.exp(-np.abs(x)/10)
plt.plot(x, y)
plt.grid(True)
plt.show()