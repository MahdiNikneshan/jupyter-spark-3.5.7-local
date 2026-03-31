from pyspark.sql import SparkSession

def main() -> None:
    spark = (
        SparkSession.builder
        .appName("spark-check")
        .master("spark://spark-master:7077")
        .getOrCreate()
    )

    data = [1, 2, 3, 4, 5]
    df = spark.createDataFrame([(x,) for x in data], ["value"])
    result = df.groupBy().sum("value").collect()[0][0]

    print(f"Sum result: {result}")
    spark.stop()


if __name__ == "__main__":
    main()
