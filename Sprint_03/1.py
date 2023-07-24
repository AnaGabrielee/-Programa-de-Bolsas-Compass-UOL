import datetime


def calcular_ano_completara_100_anos():
    nome = input("Digite o nome da pessoa: ")
    idade_atual = int(input("Digite a idade atual da pessoa: "))

    # Obtém o ano atual
    ano_atual = datetime.datetime.now().year

    ano_completara_100_anos = ano_atual + (100 - idade_atual)

    print(f"{nome} completará 100 anos em {ano_completara_100_anos}.")


calcular_ano_completara_100_anos()
