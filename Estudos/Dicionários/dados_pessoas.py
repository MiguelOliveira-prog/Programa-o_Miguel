lista_geral = []

dados_pessoas = {}

while True:
    
    nome = input("Nome: ")
    
    dados_pessoas["Nome"] = nome
    
    sexo = input("Sexo: [M/F]").upper()
    
    dados_pessoas["Sexo"] = sexo
    
    idade = int(input("Idade: "))
    
    dados_pessoas["Idade"] = idade
    
    dados_copia = dados_pessoas.copy()
    
    lista_geral.append(dados_copia)
    
    dados_pessoas.clear()
    
    opcao = input("Quer continuar? [S/N]")
    
    if opcao.lower() == "n":
        
        break 
    
    else:
        
        continue
    
lista_idades = []

lista_mulheres = []

for item in lista_geral:
    
    lista_idades.append(item["Idade"])
    
media = sum(lista_idades) / len(lista_geral)

for pessoa in lista_geral:
    
    if pessoa["Sexo"] == "F":
        
        lista_mulheres.append(pessoa["Nome"])

print(f"O grupo tem {len(lista_geral)} pessoas")

print(f"A média de idade é de {media} anos")

print(f"As mulheres cadastradas foram {lista_mulheres}")

print("Lista das pessoas que estão acima da média: ")

for cadastro in lista_geral:
    
    if cadastro["Idade"] > media:
        
        print(f"Nome = {cadastro["Nome"]}; Sexo = {cadastro["Sexo"]}; Idade = {cadastro["Idade"]}")



