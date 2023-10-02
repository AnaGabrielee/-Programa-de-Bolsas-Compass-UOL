from pyspark.sql import SparkSession
from pyspark.sql.functions import col
 
spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()
 
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False).withColumnRenamed("_c0", "Nomes")
 
df_nomes.printSchema()
 
df_nomes.show(10)