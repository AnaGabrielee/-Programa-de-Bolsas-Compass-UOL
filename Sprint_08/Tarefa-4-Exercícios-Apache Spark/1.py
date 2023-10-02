from pyspark.sql import SparkSession
 
 
spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()
 
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False)
 
df_nomes.show(5)