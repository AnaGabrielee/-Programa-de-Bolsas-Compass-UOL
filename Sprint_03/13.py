def my_map(lista, f):
    return [f(elemento) for elemento in lista]


def potencia_de_2(x):
    return x ** 2


lista_entrada = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista_resultado = my_map(lista_entrada, potencia_de_2)
print(lista_resultado)
