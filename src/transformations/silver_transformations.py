from pyspark.sql import functions as F

def silver_transform(spark, bronze_table, silver_table):
    print("Starting Silver Ingestion")

    bronze_df = spark.read.table(bronze_table)
    bronze_df.printSchema()

    row_count = bronze_df.count()
    print(f"Bronze row count: {row_count}")