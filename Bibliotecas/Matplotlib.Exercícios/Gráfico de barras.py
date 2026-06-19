import matplotlib.pyplot as plt
import numpy as np

#Todo: Gráfico de barras

categorias = np.array(["Cereais", "Vegetais", "Frutas", "Gorduras", "Proteínas", "Doces"])

valores = np.array([4, 7, 9, 5, 10, 11])

#? plt.bar() = Gráfico de barras 
plt.bar(categorias, valores)

plt.title("Consumo diário", fontsize = 20,
                            family = "Arial",
                            fontweight = "bold",
                            color = "black")

plt.xlabel("Categorias",  fontsize = 15,
                            family = "Arial",
                            fontweight = "bold",
                            color = "black")

plt.ylabel("Quantidade ingerida", fontsize = 15,
                            family = "Arial",
                            fontweight = "bold",
                            color = "black")

plt.show()