query_quantidade_pais_geracao = """

SELECT Pais,

       CASE

           WHEN AnoNascimento BETWEEN 1944 AND 1964 THEN 'Baby Boomers'

           WHEN AnoNascimento BETWEEN 1965 AND 1979 THEN 'Geração X'

           WHEN AnoNascimento BETWEEN 1980 AND 1994 THEN 'Millennials'

           WHEN AnoNascimento BETWEEN 1995 AND 2015 THEN 'Geração Z'

           ELSE 'Outros'

       END AS Geracao,

       COUNT(*) AS Quantidade

FROM pessoas

GROUP BY Pais, Geracao

ORDER BY Pais, Geracao

"""

df_quantidade_pais_geracao = spark.sql(query_quantidade_pais_geracao)

df_quantidade_pais_geracao.show()