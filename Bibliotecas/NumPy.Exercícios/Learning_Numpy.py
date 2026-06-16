import numpy as np

#! Criando o array

my_array  = np.array([
    
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

#? Usando shape para ver as informações do array

print(my_array.shape) 

#* Vendo as dimensões do array com ndim

print(my_array.ndim)

#TODO: Vendo total de elementos do array com size

print(my_array.size)

#! Vendo os tipos de dados com dtype

print(my_array.dtype)

#? Criando matrizes notáveis

print(np.zeros((3,3)))
print()
print(np.ones((2,2)))
print()
print(np.full((3,3), 10))
print()
print(np.eye(3,3))
print()
print(np.identity(3))


#* Trabalhando com sequências

#TODO: Criando uma sequência com array np.arange()

array_sequencia = np.arange(0,10)
print(array_sequencia)

print()

#! Criando intervalos iguais com np.linspace()

array_igual = np.linspace(1,10,5)
print(array_igual)

print()

#?