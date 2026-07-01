from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark = SparkSession.builder.appName("Employee Analytics").getOrCreate()

df = spark.read.csv(
    "employees.csv",
    header=True,
    inferSchema=True
)

print("Original Dataset")
df.show()
print("IT Employees")

it_df = df.filter(df.Department == "IT")

it_df.show()
print("Average Salary by Department")

df.groupBy("Department").avg("Salary").show()
print("Adding Bonus Column")

bonus_df = df.withColumn("Bonus", col("Salary") * 0.10)

bonus_df.show()
print("Employees Sorted by Salary")

bonus_df.orderBy(col("Salary").desc()).show()
bonus_df.write.mode("overwrite").option("header", True).csv("output")
spark.stop()