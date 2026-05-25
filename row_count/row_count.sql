SELECT 'customer_landing' AS table_name, COUNT(*) AS row_count
FROM customer_landing

UNION ALL

SELECT 'accelerometer_landing', COUNT(*)
FROM accelerometer_landing

UNION ALL

SELECT 'step_trainer_landing', COUNT(*)
FROM step_trainer_landing

UNION ALL

SELECT 'customer_trusted', COUNT(*)
FROM customer_trusted

UNION ALL

SELECT 'accelerometer_trusted', COUNT(*)
FROM accelerometer_trusted

UNION ALL

SELECT 'customers_curated', COUNT(*)
FROM customers_curated

UNION ALL

SELECT 'step_trainer_trusted', COUNT(*)
FROM step_trainer_trusted

UNION ALL

SELECT 'machine_learning_curated', COUNT(*)
FROM machine_learning_curated;