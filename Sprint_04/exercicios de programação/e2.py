def conta_vogais(string):
    vogais = 'aeiouAEIOU'
    vogais_presentes = filter(lambda char: char in vogais, string)
    return len(list(vogais_presentes))


