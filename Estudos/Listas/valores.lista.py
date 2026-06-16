lista_valores = []

while True:
    
    valores = int(input("Digite um valor:"))
    
    if valores not in lista_valores:
        
        lista_valores.append(valores)
        
        print("Número adicionado com sucesso")
        
    else:
        
        print("Número duplicado, não foi adicionado")
        
    opcao = input("Você quer continuar? [S/N]")
    
    if opcao.lower() == "s":
        
        continue
    
    else:
        
        break
    
lista_valores.sort()
    
print(f"Você digitou os valores {lista_valores}")


