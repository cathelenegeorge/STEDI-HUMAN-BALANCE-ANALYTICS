from awsglue.context import GlueContext
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

customers_curated = spark.sql("""
SELECT DISTINCT c.*
FROM stedi.customer_trusted c
JOIN stedi.accelerometer_trusted a
ON c.email = a.user
""")

customers_curated.write.mode("overwrite").json(
    "s3://stedi-human-balance-1804/customer/curated/"
)
