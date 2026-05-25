
from awsglue.context import GlueContext
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

customer_trusted = spark.sql("""
SELECT *
FROM stedi.customer_landing
WHERE sharewithresearchasofdate IS NOT NULL
""")

customer_trusted.write.mode("overwrite").json(
    "s3://stedi-human-balance-1804/customer/trusted/"
)
