from functools import reduce


def calcula_saldo(lancamentos) -> float:
    def calcular_valor(
        lancamento): return lancamento[0] if lancamento[1] == 'C' else -lancamento[0]
    valores_lancamentos = map(calcular_valor, lancamentos)
    saldo = reduce(lambda x, y: x + y, valores_lancamentos, 0)
    return saldo


lancamentos = [
    (200, 'D'),
    (300, 'C'),
    (100, 'C')
]

resultado = calcula_saldo(lancamentos)
print(resultado)
