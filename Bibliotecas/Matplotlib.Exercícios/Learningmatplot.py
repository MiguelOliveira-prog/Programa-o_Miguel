import matplotlib.pyplot as plt
import numpy as np

#! plot() pega valores de x e y e liga-os com uma linha

#? plt.figure() faz o gráfico em uma figura

x = np.array([1,2,3,4])

y = x ** 2

y2 = x ** 3

y3 = 2 * x + 4

line_style = dict(marker = "o", 
                  markersize = 20,
                  markerfacecolor = "cyan",
                  markeredgecolor = "yellow",
                  linestyle = "dashed",
                  linewidth = 3)

plt.figure()

plt.plot(x, y, **line_style)

plt.plot(x, y2, **line_style)

plt.plot(x, y3, **line_style)

plt.show()

#Todo: marker marca o gráfico com algo específico, markersize = tamanho
#Todo: markerfacecolor = cor do marcador, markeredgecolor = cor da borda

#* linestyle = design da linha, linewidth = tamanho da linha

