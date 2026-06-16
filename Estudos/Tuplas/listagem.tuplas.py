listagem = ("Manteiga", 10.00, "Pepino", 3.00, "Maçã", 2.00,
            
    "Amaciante", 5.50, "Desinfetante", 9.00, "Lápis", 1.00,  "Borracha", 2.50 
)




def pontinhos():
    
    print("-------------------------------------")
    

pontinhos()
print("         LISTAGEM DE PREÇOS"
      
)
pontinhos()



for produto in range(len(listagem)):
    
    if produto % 2 == 0:
        
        print(f"{listagem[produto]:.<30} R${listagem[produto + 1]:.2f}")
        
