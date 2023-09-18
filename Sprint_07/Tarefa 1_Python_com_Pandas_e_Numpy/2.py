import pandas as pd

df = pd.read_csv('actors.csv')


media_numero_de_filmes = df['Number of Movies'].mean()

print(f"2. Média da coluna 'Number of Movies': {media_numero_de_filmes:.2f}")