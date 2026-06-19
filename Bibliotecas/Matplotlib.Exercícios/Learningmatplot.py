import matplotlib.pyplot as plt
import numpy as np

#Todo: Aprendendo Matplolib

#? plot() pega valores de x e y e liga-os com uma linha
#? plt.figure() faz o gráfico em uma figura

x = np.array([1,2,3,4])

y = x ** 2

y2 = x ** 3

y3 = 2 * x + 4

#! marker = marcador do gráfico, markersize = tamanho do marker, markerfacecolor = cor do marker
#! markeredgecolor = muda a cor da borda, linestyle = muda o estilo das linhas,
#! linewidth = expessura da linha 
line_style = dict(marker = "o", 
                  markersize = 20,
                  markerfacecolor = "cyan",
                  markeredgecolor = "yellow",
                  linestyle = "dashed",
                  linewidth = 3)


#* **(nome_dicionario) descompacta o dicionário 

plt.plot(x, y, **line_style)

plt.plot(x, y2, **line_style)

plt.plot(x, y3, **line_style)

#? plt.grid = Adiciona linhas de grade no gráfico
plt.grid()

#! fontsize = Tamanho da fonte, family = tipo de fonte, fontweight = modo da fonte
#! color = cor da fonte

#? plt.title() = Título do gráfico
plt.title("Crescimento industrial", fontsize = 25,
                                    family = "Arial",
                                    fontweight = "bold",
                                    color = "black")

#? plt.xlabel() = Título do eixo x
plt.xlabel("Ano", fontsize = 20,
                  family = "Arial",
                  fontweight = "bold",
                  color = "gray")

#? plt.ylabel() = Título do eixo y
plt.ylabel("Número de indústrias", fontsize = 20,
                  family = "Arial",
                  fontweight = "bold",
                  color = "gray")

#! axis = um dos eixos, both = Altera os dois eixos

#? plt.tick_params
plt.tick_params(axis = "both",
                colors = "red")

#? plt.xticks() Altera o rótulo do eixo x
plt.xticks(x)

#? plt.show() mostra o gráfico
plt.show()

