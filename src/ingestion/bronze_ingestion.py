from pyspark.sql.types import (
    StringType,
    StructType,
    StructField
)

CRITEO_COLUMNS = [
    "timestamp",
    "uid",
    "campaign",
    "conversion",
    "conversion_timestamp",
    "conversion_id",
    "attribution",
    "click",
    "click_pos",
    "click_nb",
    "cost",
    "cpo",
    "time_since_last_click",
    "cat1",
    "cat2",
    "cat3",
    "cat4",
    "cat5",
    "cat6",
    "cat7",
    "cat8",
    "cat9"
]

CRITEO_SCHEMA = StructType([
    StructField(column, StringType(), True)
    for column in CRITEO_COLUMNS
])

from pyspark.sql.functions import (
    current_timestamp,
    input_file_name
)


def ingest_bronze(spark, source_path, target_table):
    """
    Read raw Criteo TSV data and write to Bronze Delta table.
    """

    print("Starting Bronze ingestion...")

    raw_df = (
        spark.read
        .format("csv")
        .option("sep", "\t")
        .option("header", "false")
        .option("mode", "PERMISSIVE")
        .schema(CRITEO_SCHEMA)
        .load(source_path)
    )

    bronze_df = (
        raw_df
        .withColumn("_ingested_at", current_timestamp())
        .withColumn("_source_file", input_file_name())
    )

    (
        bronze_df
        .write
        .format("delta")
        .mode("overwrite")
        .saveAsTable(target_table)
    )

    print(f"Bronze ingestion completed: {target_table}")

    return bronze_df