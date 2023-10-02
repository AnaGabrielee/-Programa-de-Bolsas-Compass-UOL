from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, rand
 
spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()
 
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False).withColumnRenamed("_c0", "Nomes")
 
df_nomes = df_nomes.withColumn("Escolaridade", when(rand() < 0.33, "Fundamental")
                                  .when(rand() < 0.67, "Medio")
                                  .otherwise("Superior"))
 
df_nomes.printSchema()
 
df_nomes.show(10)
 
spark.stop()