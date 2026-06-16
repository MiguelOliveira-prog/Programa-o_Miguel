lista_numeros = []

while True:
    
    valor = int(input("Digite um número"))
    
    lista_numeros.append(valor)
    
    escolha = input("Você quer continuar? [S/N]?")
    
    if escolha.upper() == "N":
        
        break 
    
total_numeros = len(lista_numeros)
    
copia_lista = lista_numeros.copy()
    
copia_lista.sort(reverse = True)


print(f"O total de números digitados foi {total_numeros}")
print()
print(f"A lista de valores de forma decrescente é {copia_lista}")
print()
if 5 in lista_numeros:
    
    print("O número 5 foi digitado e está na lista")
    
else:
    
    print("O número 5 não foi digitado e não está na lista")