numero1 = int(input("Digite um número"))

numero2 = int(input("Digite outro número"))

numero3 = int(input("Digite mais um número")) 

numero4 = int(input("Digite mais um número"))

dados = (numero1, numero2, numero3, numero4)

print(f"Você digitou os valores {dados}")

contador_nine = 0 

for numero in dados:
    
    if numero == 9:
        
        contador_nine += 1
        
print(f"O valor 9 apareceu {contador_nine} vezes")
        
if 3 in dados:
    
    print(f"O número 3 está na posição {dados.index(3)}")
    
else:
    
    print("O número 3 não está entre os números digitados")
    

print("Os números pares digitados foram:", end = " ")

for valor in dados:
    
    if valor % 2 == 0:
        
        print(valor, end = ",")