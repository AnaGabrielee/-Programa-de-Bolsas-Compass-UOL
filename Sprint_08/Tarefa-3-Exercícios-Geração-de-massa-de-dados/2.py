lista = [
    "Cachorro",
    "Gato",
    "Elefante",
    "Leão",
    "Tigre",
    "Girafa",
    "Zebra",
    "Cavalo",
    "Panda",
    "Gorila",
    "Pinguim",
    "Baleia",
    "Tubarão",
    "Pássaro",
    "Coelho",
    "Raposa",
    "Cobra",
    "Jacaré",
    "Macaco",
    "Urso"
]

novaLista = sorted(lista)
print(novaLista)
for i in novaLista:
    print(i)


with open("animals.csv",'w') as arquivo:
    for i in novaLista:
        arquivo.write(f"{i}\n")