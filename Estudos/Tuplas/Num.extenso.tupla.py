#Criando nomes por extenso
nomes_extenso = (
    
    "zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito",
    "nove", "dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete",
    "dezoito", "dezenove", "vinte"
    
)

#Criando a escolha

while True:
    
    escolha = int(input("Digite um número entre 0 e 20:"))
    
    if escolha < 0 or escolha > 20:
    
        print("O número tem que estar no intervalo de 0 a 20")
        
    elif escolha in range(0,21):
        
        break
    
resultado = nomes_extenso[escolha]
    
print(f"Você digitou o número {resultado}")