nome_jogador = input("Nome do jogador")

partidas = int(input(f"Quantas partidas {nome_jogador} jogou?"))

dados_jogador = {"Nome": nome_jogador}

gols_por_partida = []

for valor in range(partidas):
    
    gols = int(input(f"Quantos gols na partida {valor + 1}?"))
    
    print()
    
    gols_por_partida.append(gols)
    
dados_jogador["Gols"] = gols_por_partida

dados_jogador["Total"] = sum(gols_por_partida)

for chave, value in dados_jogador.items():
    
    print(f"O campo {chave} tem valor {value}")
    print()
    
print(f"O jogador {nome_jogador} jogou {partidas} partidas")
print()

contador = 1

for item in gols_por_partida:
    
    print(f"=> Na partida {contador}, fez {item} gols")
    
    contador += 1
        
print(f"Foi um total de {dados_jogador["Total"]} gols")
