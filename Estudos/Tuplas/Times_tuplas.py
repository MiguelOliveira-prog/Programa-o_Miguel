def linhas():
    
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    

tabela_brasileirao = (
    
    "Flamengo", "Santos", "Palmeiras", "Grêmio", "Athletico-PR", "São Paulo", "Internacional",
    "Corinthians", "Fortaleza", "Goiás", "Bahia", "Vasco", "Atlético-MG", "Fluminense", "Botafogo",
    "Ceará", "Cruzeiro", "CSA", "Chapecoense", "Avaí"
    
)

lista_tabela = list(tabela_brasileirao)

tabela_alfabetica = sorted(lista_tabela)

linhas()
print(f"Lista dos times do brasileirão: {tabela_brasileirao}")
linhas()
print(f"Os cincos primeiros times são: {tabela_brasileirao[0:5]}")
linhas()
print(f"Os quatro últimos times são: {tabela_brasileirao[17:21]}")
linhas()
print(f"Times em ordem alfabética: {tabela_alfabetica}")
linhas()
print(f"A posição da Chapecoense é {tabela_brasileirao.index("Chapecoense") + 1}")



