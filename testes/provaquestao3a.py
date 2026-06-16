jogos = [
    "Brasil 3 x 1 Croácia",
    "Brasil 0 x 0 México",
    "Brasil 4 x 1 Camarões",
    "Brasil 1 x 1 Chile",
    "Brasil 2 x 1 Colômbia",
    "Brasil 1 x 7 Alemanha",
    "Brasil 0 x 3 Holanda"
]

lista_partidas = []

for partida in jogos:
    
    lista_partidas.append(partida.split())
    
invicto = 0 

for jogo in lista_partidas:
    
    gol_brasil = int(jogo[1])
        
    gol_adversario = int(jogo[3])
    
    if gol_brasil < gol_adversario:
        
        break
    
    invicto += 1
    
print(f"O Brasil ficou {invicto} partidas invicto")

