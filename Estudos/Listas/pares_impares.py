lista_geral = []

lista_pares = []

lista_impares = []

while True:
    
    valor = int(input("Digite um número"))
    
    lista_geral.append(valor)
    
    escolha = input("Deseja continuar? [S/N]")
    
    if escolha.upper() == "N":
        
        break 
    
for numero in lista_geral:
    
    if numero % 2 == 0:
        
        lista_pares.append(numero)
        
    else:
        
        lista_impares.append(numero)
        
print(f"Os números digtados foram: {lista_geral}")
print()
if len(lista_impares) == 0:
    
    print("A lista não possui elementos ímpares")

else:
    
    print(f"A lista dos ímapres foi {lista_impares}")
    
if len(lista_pares) == 0:
    
    print("A lista dos pares não possui elementos")
    
else:
    
    print(f"A lista dos pares é {lista_pares}")
    

    
    