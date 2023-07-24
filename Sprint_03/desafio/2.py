def ler_dados_csv():
    dados = []
    with open('actors.csv', 'r') as arquivo:
        cabecalho = arquivo.readline().strip().split(',')
        for linha in arquivo:
            campos = linha.strip().split(',')
            if len(campos) == len(cabecalho):
                ator = {}
                for i, campo in enumerate(campos):
                    ator[cabecalho[i]] = campo.strip()
                dados.append(ator)
    return dados


def calcular_media_faturamento_bruto(dados):
    total_faturamento = 0
    total_atores = len(dados)

    for ator in dados:
        faturamento_bruto = float(ator['Total Gross'].replace(',', ''))
        total_faturamento += faturamento_bruto

    media_faturamento_bruto = total_faturamento / total_atores
    return media_faturamento_bruto


if __name__ == '__main__':
    dados_csv = ler_dados_csv()
    media_faturamento_bruto = calcular_media_faturamento_bruto(dados_csv)

    with open('etapa-2.txt', 'w') as arquivo_saida:
        arquivo_saida.write(
            f'Media de faturamento bruto por ator: {media_faturamento_bruto:.2f}\n')
