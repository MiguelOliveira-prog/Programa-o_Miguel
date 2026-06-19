import matplotlib.pyplot as plt
import numpy as np

#Todo: Gráfico de pizza

categorias = np.array(["calouro", "Segundo-anista", "Terceiro-anista", "Formando"])

valores = np.array([300, 250, 275, 225])

cores = ["red", "blue", ]

#! labels = rótulos 
#! autopct = autoporcentagem, "%1f"

#* Para escolher as cores, criar lista e 

#? plt.pie() = Gráfico de pizza
plt.pie(valores, labels = categorias,
                 autopct = "%1.1f%%")

plt.show()

