class Aviao:
    def __init__(self, modelo, velocidade_maxima, capacidade, cor="Azul"):
        self.modelo = modelo
        self.velocidade_maxima = velocidade_maxima
        self.cor = cor
        self.capacidade = capacidade


avioes = [
    Aviao("BOIENG456", "1500 km/h", "400 passageiros"),
    Aviao("Embraer Praetor 600", "863 km/h", "14 passageiros"),
    Aviao("Antonov An-2", "258 km/h", "12 passageiros")
]

for aviao in avioes:
    print(f"O avião de modelo '{aviao.modelo}' possui uma velocidade máxima de '{aviao.velocidade_maxima}', capacidade para '{aviao.capacidade}' e é da cor '{aviao.cor}'.")
