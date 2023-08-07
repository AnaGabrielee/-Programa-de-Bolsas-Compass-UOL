def calcular_valor_maximo(operadores, operandos):
    operacoes = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y,
        '%': lambda x, y: x % y
    }
    resultados = map(lambda op_x_y: operacoes[op_x_y[0]](*op_x_y[1]), zip(operadores, operandos))
    return max(resultados)
