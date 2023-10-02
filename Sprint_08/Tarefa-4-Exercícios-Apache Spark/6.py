from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, expr
 
spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Completo") \
    .getOrCreate()
 
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False).withColumnRenamed("_c0", "Nomes")
 
df_nomes = df_nomes.withColumn("AnoNascimento", expr("cast(1945 + rand() * (2010 - 1945 + 1) as int)"))
 
df_nomes.printSchema()
 
df_nomes.show(10)
 
df_select = df_nomes.filter(df_nomes["AnoNascimento"] > 2000)
 
df_select.show(10)
 
spark.stop()
 