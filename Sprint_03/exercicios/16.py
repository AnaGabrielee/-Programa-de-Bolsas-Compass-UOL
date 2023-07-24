def soma_numeros(string_numeros):
    numeros = string_numeros.split(',')
    soma = sum(int(numero) for numero in numeros)
    return soma


string_numeros = "1,3,4,6,10,76"
soma_valores = soma_numeros(string_numeros)
print(soma_valores)
