from pyspark.sql import functions as F

def campaign_aggregations(silver_df):

    campaign_df = (
        silver_df
        .groupBy("campaign")
        .agg(
            F.count("*").alias("impressions"),
            F.sum("click").alias("clicks"),
            F.sum("conversion").alias("conversions"),
            F.sum("attribution").alias("attributed_conversions"),
            F.sum("cost").alias("total_cost")
        )
    )

    return campaign_df

def calculate_campaign_metrics(campaign_df):

    campaign_df = (
        campaign_df
        .withColumn(
            "ctr",
            F.round(F.col("clicks") / F.col("impressions") * 100, 2)
        )
        .withColumn(
            "cvr",
            F.round(F.col("conversions") / F.col("clicks") * 100, 2)
        )
        .withColumn(
            "cpc",
            F.round(F.col("total_cost") / F.col("clicks"), 2)
        )
        .withColumn(
            "cpa",
            F.round(F.col("total_cost") / F.col("conversions"), 2)
        )
    )

    return campaign_df

def gold_transform(spark, silver_table, gold_table):

    print("Starting Gold Transformation")

    silver_df = spark.read.table(silver_table)

    campaign_df = campaign_aggregations(silver_df)

    campaign_df = calculate_campaign_metrics(campaign_df)

    campaign_count = campaign_df.count()
    print(f"Campaigns processed: {campaign_count}")

    (
        campaign_df.write
        .format("delta")
        .mode("overwrite")
        .saveAsTable(gold_table)
    )

    print(f"Gold transformation completed: {gold_table}")

    return campaign_df