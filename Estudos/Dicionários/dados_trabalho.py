dados = {}

nome = input("Nome:")

nascimento = int(input("Ano de nascimento:"))

clt = int(input("Carteira de trabalho ('0 não tem'):"))

idade = 2026 - nascimento

dados = {
    "Nome": nome,
    "Idade": idade,
    "Carteira de trabalho": clt   
}



if clt != 0:
    
    data_contratacao = int(input("Data de contratação"))
    
    salario = float(input("Salário:"))
    
    idade_inicio = data_contratacao - nascimento
    
    aposentadoria = idade_inicio + 35 
    
    dados["Ano de contratação"] = data_contratacao
    
    dados["Salário"] = salario
    
    dados["Aposentadoria"] = aposentadoria
    
print(dados)

for chave, valor in dados.items():
    
    print(f"{chave} tem o valor {valor}")
    
