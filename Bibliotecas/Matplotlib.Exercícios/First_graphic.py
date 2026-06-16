import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 5, 10)

y = x ** 2

plt.plot(x, y)

plt.title("Gráfico de  y = x²")

plt.xlabel("Valores de x")

plt.ylabel("Valores de y")

plt.show()

