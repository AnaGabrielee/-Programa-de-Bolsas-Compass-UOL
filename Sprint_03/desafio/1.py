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


def ator_maior_numero_filmes(dados):
    maior_numero_filmes = 0
    ator_maior = ""
    for ator in dados:
        numero_filmes = int(ator['Number of Movies'])
        if numero_filmes > maior_numero_filmes:
            maior_numero_filmes = numero_filmes
            ator_maior = ator['Actor']
    return ator_maior, maior_numero_filmes


dados_csv = ler_dados_csv()

ator_maior, maior_numero_filmes = ator_maior_numero_filmes(dados_csv)

with open('etapa-1.txt', 'w') as arquivo_saida:
    arquivo_saida.write(
        f"O ator ou a atriz que tem o maior numero de filmes feitos e: {ator_maior}\n")
    arquivo_saida.write(f"Quantidade de filmes: {maior_numero_filmes}\n")
