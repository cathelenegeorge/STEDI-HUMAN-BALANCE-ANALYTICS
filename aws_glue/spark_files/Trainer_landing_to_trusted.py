from awsglue.context import GlueContext
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

step_trainer_trusted = spark.sql("""
SELECT s.*
FROM stedi.step_trainer_landing s
JOIN stedi.customers_curated c
ON s.serialnumber = c.serialnumber
""")

step_trainer_trusted.write.mode("overwrite").json(
    "s3://stedi-human-balance-1804/step_trainer/trusted/"
)