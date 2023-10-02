
df_nomes.createOrReplaceTempView("pessoas")

query = "SELECT * FROM pessoas WHERE AnoNascimento >= 2000"
df_select_sql = spark.sql(query)
df_select_sql.show(10)
