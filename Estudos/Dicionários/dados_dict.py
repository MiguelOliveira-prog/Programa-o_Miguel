nome_aluno = input("Digite seu nome")

media_aluno = float(input("Digite sua média"))

dict_dados = {}

dict_dados['Nome'] = nome_aluno

dict_dados['Média'] = media_aluno

if media_aluno >= 7:
    
    dict_dados['Situação'] = "Aprovado"
    
else:
    
    dict_dados['Situação'] = "Reprovado"


print(f"As informações do aluno {nome_aluno} são: {dict_dados}")

