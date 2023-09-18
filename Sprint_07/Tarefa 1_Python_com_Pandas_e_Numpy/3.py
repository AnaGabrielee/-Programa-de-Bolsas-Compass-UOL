import pandas as pd

df = pd.read_csv('actors.csv')


df['Media por Filme'] = df['Total Gross'] / df['Number of Movies']

indice_ator_com_maior_media = df['Media por Filme'].idxmax()

ator_com_maior_media_por_filme = df.loc[indice_ator_com_maior_media]

print(f"3. Ator/Atriz com a maior média por filme (baseado em Total Gross): {ator_com_maior_media_por_filme['Actor']} ({ator_com_maior_media_por_filme['Media por Filme']:.2f} por filme)")