import random

random_list = random.sample(range(500), 50)
random_list.sort()

valor_minimo = min(random_list)
valor_maximo = max(random_list)
media = sum(random_list) / len(random_list)

tamanho_lista = len(random_list)
if tamanho_lista % 2 == 0:
    mediana = (random_list[tamanho_lista // 2 - 1] +
               random_list[tamanho_lista // 2]) / 2
else:
    mediana = random_list[tamanho_lista // 2]

print("Media: {:.2f}, Mediana: {:.1f}, Mínimo: {}, Máximo: {}".format(
    media, mediana, valor_minimo, valor_maximo))
