import time


def modulo(n):

    if n >= 0:

        return n
    
    else:

        return -n

def contador():

    print("===============================")
    print("Contagem de 1 até 10 de 1 em 1:")

    for numero in range(1,11):

        print(numero, end = " ")

        time.sleep(0.5)

    print()
    print("================================")


contador()


def contador_inverso():

    for numero in range(10, -1, -2):

        print(numero, end = " ")

        time.sleep(0.5)

    print()
    print("=================================")

contador_inverso()


inicio = int(input("Início: "))

fim = int(input("Fim: "))

passo = int(input("Passo: "))


def contador_parametro(inicio, fim, passo):

    if passo == 0:

        passo = 1

    if inicio > fim and passo > 0:

        passo = -passo

    for numero in range(inicio, fim + (1 if passo > 0 else -1), passo):

        print(numero, end = " ")

        time.sleep(0.5)

    print()
    print("====================================")

contador_parametro(inicio, fim - modulo(passo), passo)



