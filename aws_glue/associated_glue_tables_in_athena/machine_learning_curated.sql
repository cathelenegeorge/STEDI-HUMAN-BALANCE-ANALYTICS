CREATE EXTERNAL TABLE machine_learning_curated (
    user string,
    timestamp bigint,
    x double,
    y double,
    z double,
    distancefromobject int,
    sensorreadingtime bigint
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://stedi-human-balance-1804/machine_learning/machine_learning_curated/';