CREATE EXTERNAL TABLE step_trainer_trusted (
    sensorreadingtime bigint,
    serialnumber string,
    distancefromobject int
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://stedi-human-balance-1804/step_trainer/trusted/';