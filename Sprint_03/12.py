import json


def ler_arquivo_json(nome_arquivo):
    try:
        with open(nome_arquivo, 'r') as arquivo:
            dados_json = json.load(arquivo)
            print(dados_json)

    except FileNotFoundError:
        print("O arquivo especificado não foi encontrado.")
    except json.JSONDecodeError as e:
        print(f"Erro de parsing do JSON: {e}")
    except Exception as e:
        print(f"Ocorreu um erro ao ler o arquivo JSON: {e}")


nome_arquivo = "person.json"
ler_arquivo_json(nome_arquivo)
