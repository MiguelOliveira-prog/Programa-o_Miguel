import random as rd
import time
from operator import itemgetter

def pular_linha():
    
    print()
    


valor_dados = {}

contador = 0

for i in range(0,4):
    
    valor_dados[f'Jogador {contador + 1}'] = rd.randint(1,6)
    
    contador += 1
    
ranking = []
    
print("Valores sorteados:")

for chave, valor in valor_dados.items():
    
    print(f"O {chave} tirou {valor}")
    
    time.sleep(1)
    
ranking = sorted(valor_dados.items(), key = itemgetter(1), reverse = True)
    
print("====================================")

print("Ranking:")
pular_linha()
for indice, tupla in enumerate(ranking):
    
    print(f"{indice + 1} lugar: {tupla[0]} com {tupla[1]} pontos")
    



