query_millennials = "SELECT COUNT(*) AS CountMillennials FROM pessoas WHERE AnoNascimento >= 1980 AND AnoNascimento <= 1994"

df_count_millennials = spark.sql(query_millennials)

df_count_millennials.show()