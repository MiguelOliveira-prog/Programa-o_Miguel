def pular_linha():
    
    print()
    
    

contador = 0

lista_numeros = []

for numero in range(5):
    
    numero = int(input(f"Digite um número para a posição {contador}:"))
    
    pular_linha()
    
    lista_numeros.append(numero)
    
    contador += 1
    
maior = max(lista_numeros)

menor = min(lista_numeros)

indice_maior = []

indice_menor = []

for indice, chave in enumerate(lista_numeros):
    
    if chave == maior:
        
        indice_maior.append(indice)
        
    if chave == menor:
        
        indice_menor.append(indice)
        
print(f"O maior valor digitado foi {maior}, nas posições {indice_maior}")
print()
print(f"O menor valor digitado foi {menor}, nas posições {indice_menor}")



