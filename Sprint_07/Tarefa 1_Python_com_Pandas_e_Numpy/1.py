import pandas as pd

df = pd.read_csv('actors.csv')

ator_com_mais_filmes = df[df['Number of Movies'] == df['Number of Movies'].max()]
numero_de_filmes = ator_com_mais_filmes['Number of Movies'].values[0]

print(f"1. Ator/Atriz com o maior número de filmes: {ator_com_mais_filmes['Actor'].values[0]} ({numero_de_filmes} filmes)")