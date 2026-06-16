print("Controle de terrenos")
print("--------------------")

def area(largura, comprimento):
    
    print(f"A área de um terreno {largura}x{comprimento} é {largura * comprimento}m²")
    
    
largura = float(input("largura (m):"))

comprimento = float(input("comprimento (m)"))

area(largura, comprimento) 