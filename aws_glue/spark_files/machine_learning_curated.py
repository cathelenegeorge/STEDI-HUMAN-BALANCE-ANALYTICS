from awsglue.context import GlueContext
from pyspark.context import SparkContext

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

machine_learning_curated = spark.sql("""
SELECT
    a.user,
    a.timestamp,
    a.x,
    a.y,
    a.z,
    s.distancefromobject,
    s.sensorreadingtime
FROM stedi.accelerometer_trusted a
JOIN stedi.step_trainer_trusted s
ON a.timestamp = s.sensorreadingtime
""")

machine_learning_curated.write.mode("overwrite").json(
    "s3://stedi-human-balance-1804/machine_learning/machine_learning_curated/"
)