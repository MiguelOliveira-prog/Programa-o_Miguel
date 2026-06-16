palavras = ("rick", "fone", "jackson", "jumento", "fono")

vogais = ("a", "e", "i", "o", "u")

for elemento in palavras:
    
    print(f"As vogais da palavra {elemento}, são:", end = " ")
    
    for letra in elemento:
        
        if letra in vogais:
            
            print(f"{letra}", end = " ")
            
    print()