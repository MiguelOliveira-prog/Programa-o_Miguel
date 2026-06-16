def dados(nome, idade, cidade = "Maceió"):
    
    print(f"Seu nome é {nome}, você tem {idade} anos e mora na cidade de {cidade}")
    

nome = input("Digite seu nome")

idade = input("Digite sua idade")

dados(nome, idade)