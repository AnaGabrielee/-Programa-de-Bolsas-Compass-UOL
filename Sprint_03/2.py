def verifica_par_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"


for i in range(3):
    numero = int(input("Digite um número: "))
    resultado = verifica_par_impar(numero)
    print(f"{resultado}: {numero}")
