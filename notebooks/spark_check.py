"""Smoke test: run a small job on the cluster and check the result and the workers used."""
import os
import socket

from pyspark.sql import SparkSession


def main() -> None:
    spark = (
        SparkSession.builder.appName("spark-check")
        .master(os.environ.get("SPARK_MASTER", "spark://spark-master:7077"))
        .getOrCreate()
    )
    try:
        total = spark.range(1, 1001).groupBy().sum("id").collect()[0][0]
        assert total == 500500, f"unexpected sum: {total}"

        hosts = (
            spark.sparkContext.parallelize(range(60), 60)
            .map(lambda _: socket.gethostname())
            .distinct()
            .collect()
        )
        print(f"Spark {spark.version}, sum = {total}, workers used: {sorted(hosts)}")
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
