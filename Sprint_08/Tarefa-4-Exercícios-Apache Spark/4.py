from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, rand
 
spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()
 
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False).withColumnRenamed("_c0", "Nomes")
 
paises_america_sul = ["Brasil", "Argentina", "Chile", "Colômbia", "Equador", "Venezuela", "Peru", "Bolívia", "Paraguai", "Uruguai", "Suriname", "Guiana", "Guiana Francesa"]
 
df_nomes = df_nomes.withColumn("Pais", when(rand() < 1/13, paises_america_sul[0])
                                  .when(rand() < 2/13, paises_america_sul[1])
                                  .when(rand() < 3/13, paises_america_sul[2])
                                  .when(rand() < 4/13, paises_america_sul[3])
                                  .when(rand() < 5/13, paises_america_sul[4])
                                  .when(rand() < 6/13, paises_america_sul[5])
                                  .when(rand() < 7/13, paises_america_sul[6])
                                  .when(rand() < 8/13, paises_america_sul[7])
                                  .when(rand() < 9/13, paises_america_sul[8])
                                  .when(rand() < 10/13, paises_america_sul[9])
                                  .when(rand() < 11/13, paises_america_sul[10])
                                  .when(rand() < 12/13, paises_america_sul[11])
                                  .otherwise(paises_america_sul[12]))
 
df_nomes.printSchema()
 
df_nomes.show(10)
 
spark.stop()