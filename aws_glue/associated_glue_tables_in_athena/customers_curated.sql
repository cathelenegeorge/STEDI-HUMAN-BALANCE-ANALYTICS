CREATE EXTERNAL TABLE IF NOT EXISTS stedi.customers_curated ( 
    serialnumber STRING, 
    sharewithpublicasofdate BIGINT, 
    birthday STRING, 
    registrationdate BIGINT, 
    sharewithresearchasofdate BIGINT, 
    customername STRING, 
    email STRING, 
    lastupdatedate BIGINT, 
    phone STRING, 
    sharewithfriendsasofdate BIGINT
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://stedi-human-balance-1804/customer/curated/';
