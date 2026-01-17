from pyspark.sql import SparkSession

def main():
    print("Initializing Spark Session with Spark Connect...")
    # Initialize Spark Session with Spark Connect
    # Adjust the remote URL if your Spark Connect server is running elsewhere
    spark = SparkSession.builder \
        .remote("sc://spark-connect-int.kitty-barb.ts.net:15002") \
        .getOrCreate()

    print("Spark Session initialized.")

    # Execute SQL to create Delta table
    print("Dropping existing table to ensure clean state...")
    spark.sql("DROP TABLE IF EXISTS spark_catalog.test_schema.test_table_1")

    print("Creating Delta table 'spark_catalog.test_schema.test_table_1' with S3 location...")
    spark.sql("CREATE DATABASE IF NOT EXISTS spark_catalog.test_schema")
    spark.sql("""
        CREATE TABLE IF NOT EXISTS spark_catalog.test_schema.test_table_1 (
            id INT, 
            name STRING
        ) 
        USING delta 
    """)
    print("Table created.")

    # Execute SQL to insert data
    print("Inserting data into 'spark_catalog.test_schema.test_table_1'...")
    spark.sql("INSERT INTO spark_catalog.test_schema.test_table_1 VALUES (1, 'Alice'), (2, 'Bob')")
    print("Data inserted.")

    # Verify data using SQL
    print("Selecting data from 'spark_catalog.test_schema.test_table_1'...")
    df = spark.sql("SELECT * FROM spark_catalog.test_schema.test_table_1")
    df.show()

    print("Finished.")

if __name__ == "__main__":
    main()