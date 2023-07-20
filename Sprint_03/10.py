def remover_duplicatas(lista):
    return list(set(lista))


lista_exemplo = ['abc', 'abc', 'abc', '123', 'abc', '123', '123']
lista_sem_duplicatas = remover_duplicatas(lista_exemplo)
print(lista_sem_duplicatas)
