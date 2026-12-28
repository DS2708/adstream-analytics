from pyspark.sql import functions as F

def remove_header(bronze_df):
    silver_df = bronze_df.filter(
    F.col("conversion") != "conversion"
)
    return silver_df


def cast_data_types(bronze_df):
    return (
        bronze_df
        .withColumn("timestamp", F.col("timestamp").cast("long"))
        .withColumn("click", F.col("click").cast("int"))
        .withColumn("conversion", F.col("conversion").cast("int"))
        .withColumn("cost", F.col("cost").cast("double"))
        .withColumn("uid", F.col("uid").cast("string"))
        .withColumn("campaign", F.col("campaign").cast("string"))
        .withColumn("conversion_id", F.col("conversion_id").cast("string"))
        .withColumn("attribution", F.col("attribution").cast("int"))
        .withColumn("click_pos", F.col("click_pos").cast("int"))
        .withColumn("click_nb", F.col("click_nb").cast("int"))
        .withColumn("conversion_timestamp", F.col("conversion_timestamp").cast("long"))
        .withColumn("cpo", F.col("cpo").cast("double"))
        .withColumn("time_since_last_click", F.col("time_since_last_click").cast("long"))
        .withColumn("cat1", F.col("cat1").cast("string"))
        .withColumn("cat2", F.col("cat2").cast("string"))
        .withColumn("cat3", F.col("cat3").cast("string"))
        .withColumn("cat4", F.col("cat4").cast("string"))
        .withColumn("cat5", F.col("cat5").cast("string"))
        .withColumn("cat6", F.col("cat6").cast("string"))
        .withColumn("cat7", F.col("cat7").cast("string"))
        .withColumn("cat8", F.col("cat8").cast("string"))
        .withColumn("cat9", F.col("cat9").cast("string"))
    )


def add_sentinel_flags(silver_df):

    SENTINEL_FLAGS = {
        "conversion_timestamp": "has_conversion_timestamp",
        "conversion_id": "has_conversion_id",
        "click_pos": "has_click_pos",
        "click_nb": "has_click_nb",
        "time_since_last_click": "has_previous_click",
    }

    for column, flag in SENTINEL_FLAGS.items():
        if column == "conversion_id":
            condition = F.col(column) != "-1"
        else:
            condition = F.col(column) != -1

        silver_df = silver_df.withColumn(flag, condition)

    return silver_df



def add_derived_columns(silver_df):
    silver_df = (
        silver_df
        .withColumn("has_click", F.col("click")==1)
        .withColumn("has_conversion", F.col("conversion")==1)
        .withColumn("is_attributed", F.col("attribution")==1)

    )
    return silver_df

def silver_transform(spark, bronze_table, silver_table):
    print("Starting Silver Ingestion")

    bronze_df = spark.read.table(bronze_table)
    bronze_df.printSchema()

    row_count = bronze_df.count()
    print(f"Bronze row count: {row_count}")