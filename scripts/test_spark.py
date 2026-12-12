from pyspark.sql.functions import sum as spark_sum
from pyspark.sql import SparkSession
import os
import sys

# Ensure Spark uses the current Python interpreter
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable


def main():
    spark = (
        SparkSession.builder
        .appName("BankGraph")
        .master("local[2]")
        .config("spark.driver.memory", "1g")
        .config("spark.ui.enabled", "false")
        .config("spark.pyspark.python", sys.executable)
        .config("spark.pyspark.driver.python", sys.executable)
        .getOrCreate()
    )

    try:
        spark.sparkContext.setLogLevel("ERROR")

        print("Python executable:", sys.executable)
        print("Spark version:", spark.version)

        transactions = [
            ("TX001", "C001", 250.00),
            ("TX002", "C002", 500.00),
            ("TX003", "C001", 150.00),
            ("TX004", "C003", 1200.00),
            ("TX005", "C002", 300.00),
        ]

        columns = [
            "transaction_id",
            "customer_id",
            "amount"
        ]

        df = spark.createDataFrame(
            transactions,
            columns
        )

        print("\nBanking Transactions")
        df.show()

        print("Total Transactions:", df.count())

        print("\nTransaction Summary by Customer")

        (
            df.groupBy("customer_id")
            .agg(spark_sum("amount").alias("total_amount"))
            .orderBy("customer_id")
            .show()
        )

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
