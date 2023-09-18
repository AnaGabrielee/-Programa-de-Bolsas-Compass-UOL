import pandas as pd

df = pd.read_csv('actors.csv')

filmes_mais_frequentes = df['#1 Movie'].value_counts()
maior_frequencia = filmes_mais_frequentes.max()
filmes_mais_frequentes = filmes_mais_frequentes[filmes_mais_frequentes == maior_frequencia]

print(f"4. Filme(s) mais frequente(s) e sua respectiva frequência:")
for filme, frequencia in zip(filmes_mais_frequentes.index, filmes_mais_frequentes.values):
    print(f"- {filme}: {frequencia} vezes")