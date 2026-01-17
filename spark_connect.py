# spark_connect_test.py
from pyspark.sql import SparkSession

# Connect to the remote Spark Connect server (default location)
# You can also set this via an environment variable: export SPARK_REMOTE="sc://localhost"
spark = SparkSession.builder.remote("sc://spark-connect-int.kitty-barb.ts.net:15002").getOrCreate()

print(">>> Spark Connect session created successfully <<<")

# Example DataFrame operation
# columns = ["id", "name"]
# data = [(1, "Sarah"), (2, "Maria"), (3, "John")]
# df = spark.createDataFrame(data).toDF(*columns)

# # Show the results (computed remotely on the Spark server)
# df.show()

# df = (
#     spark.read
#     .option("header", "true")
#     .option("inferSchema", "true")
#     .option("sep", ",")
#     .csv("s3a://ical-bucket/Overall_Loading_Jobs_Restructured.csv")
# )

# df.show(5)