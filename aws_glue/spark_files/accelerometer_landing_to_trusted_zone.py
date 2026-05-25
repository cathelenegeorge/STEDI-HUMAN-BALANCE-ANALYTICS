
from awsglue.context import GlueContext
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

accelerometer_trusted = spark.sql("""
SELECT a.*
FROM stedi.accelerometer_landing a
JOIN stedi.customer_trusted c
ON a.user = c.email
""")

accelerometer_trusted.write.mode("overwrite").json(
    "s3://stedi-human-balance-1804/accelerometer/trusted/"
)