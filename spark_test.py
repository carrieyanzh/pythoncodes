from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import os
import sys

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

# Now import and use PySpark
from pyspark.sql import SparkSession

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("SimpleTest") \
    .getOrCreate()

# Create a simple DataFrame

df.describe().show()

print("\n=== Filtered Data (Age > 28) ===")
df.filter(col("Age") > 28).show()

# Simple transformation
print("\n=== Age + 5 ===")
df.withColumn("Age_Plus_5", col("Age") + 5).show()

# Stop Spark session
spark.stop()
print("\n✅ Spark test completed successfully!")
