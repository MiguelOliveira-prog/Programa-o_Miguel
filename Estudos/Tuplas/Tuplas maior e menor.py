import random as rd 


def pular_line():
    
    print()
    


numeros = (
    
    rd.randint(0,20),
    
    rd.randint(0,20),
    
    rd.randint(0,20),
    
    rd.randint(0,20),
    
    rd.randint(0,20)
    
)


print("Os valores sortados foram:", end = " ")


for numero in numeros:
    
    print(numero, end = " ")
    
pular_line()

maior = max(numeros)


menor = min(numeros)

print(f"O maior número sorteado foi {maior}")

pular_line()

print(f"O menor número digitado foi {menor}")