import random as rd


def soma_dados(jogador_1, jogador_2):
    
    jogador1_d1 = rd.randint(1,6)
    
    jogador1_d2 = rd.randint(1,6)
    
    soma1 = jogador1_d1 + jogador1_d2
    
    jogador2_d1 = rd.randint(1,6)
    
    jogador2_d2 = rd.randint(1,6)
    
    soma2 = jogador2_d1 + jogador2_d2
    
    if soma1 > soma2:
        
        print(
            f"{jogador_1} tirou {jogador1_d1} e {jogador1_d2}, cuja soma é {soma1}, que foi a maior")
        
    elif soma1 < soma2:
        
        print(
            f"{jogador_2} tirou {jogador2_d1} e {jogador2_d2}, cuja soma é {soma2}, que foi a maior")
    
    elif soma1 == soma2:
        
        print(
            f"Como {soma1} é igual a {soma2}, os jogadores empataram")
        
        
soma_dados("Inayê", "Miguel")