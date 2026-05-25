# STEDI Human Balance Analytics

## Overview

This project implements a cloud-based data lakehouse pipeline for STEDI Human Balance Analytics using AWS services such as Amazon S3, AWS Glue, PySpark, and Amazon Athena.

The objective of the project is to ingest raw IoT and customer data, transform it through Landing, Trusted, and Curated zones, and generate a machine-learning-ready dataset for analytics and predictive modeling.

---

# Architecture

The project follows a Medallion/Lakehouse architecture:

```text
Landing Zone
    ↓
Trusted Zone
    ↓
Curated Zone
    ↓
Machine Learning Curated Dataset
```

---

# Technologies Used

- Amazon S3
- AWS Glue
- PySpark
- Amazon Athena
- SQL
- JSON

---

# Dataset Information

## 1. Customer Records

Contains customer and fulfillment information.

### Fields

- serialnumber
- sharewithpublicasofdate
- birthday
- registrationdate
- sharewithresearchasofdate
- customername
- email
- lastupdatedate
- phone
- sharewithfriendsasofdate

---

## 2. Accelerometer Records

Contains mobile application accelerometer sensor readings.

### Fields

- timestamp
- user
- x
- y
- z

---

## 3. Step Trainer Records

Contains IoT step trainer sensor data.

### Fields

- sensorreadingtime
- serialnumber
- distancefromobject

---

# S3 Data Lake Structure

```text
stedi-human-balance-1804/
│
├── customer/
│   ├── landing/
│   ├── trusted/
│   └── curated/
│
├── accelerometer/
│   ├── landing/
│   └── trusted/
│
├── step_trainer/
│   ├── landing/
│   └── trusted/
│
├── machine_learning/
│   └── curated/
│
└── athena-results/
```

---

# Landing Zone

The Landing Zone stores raw JSON data ingested into Amazon S3.

## Athena Landing Tables

The following external tables were created manually using Athena SQL DDL scripts:

- customer_landing
- accelerometer_landing
- step_trainer_landing

---

# SQL DDL Scripts

## customer_landing.sql

Creates the customer landing table from JSON data stored in S3.

## accelerometer_landing.sql

Creates the accelerometer landing table from JSON data stored in S3.

## step_trainer_landing.sql

Creates the step trainer landing table from JSON data stored in S3.

---

# Trusted Zone

The Trusted Zone contains sanitized and filtered datasets.

---

## customer_landing_to_trusted.py

Filters customer data to retain only customers who agreed to share their data for research purposes.

### Transformation Logic

```sql
SELECT *
FROM stedi.customer_landing
WHERE sharewithresearchasofdate IS NOT NULL
```

### Output

- customer_trusted

---

## accelerometer_landing_to_trusted_zone.py

Joins accelerometer data with trusted customer data using customer email addresses.

### Transformation Logic

```sql
SELECT a.*
FROM stedi.accelerometer_landing a
JOIN stedi.customer_trusted c
ON a.user = c.email
```

### Output

- accelerometer_trusted

---

## Trainer_landing_to_trusted.py

Creates trusted step trainer records using curated customer data.

### Transformation Logic

```sql
SELECT s.*
FROM stedi.step_trainer_landing s
JOIN stedi.customers_curated c
ON s.serialnumber = c.serialnumber
```

### Output

- step_trainer_trusted

---

# Curated Zone

The Curated Zone contains analytics-ready datasets.

---

## customer_trusted_to_curated.py

Creates curated customer data containing only customers who have accelerometer data and agreed to share research data.

### Transformation Logic

```sql
SELECT DISTINCT c.*
FROM stedi.customer_trusted c
JOIN stedi.accelerometer_trusted a
ON c.email = a.user
```

### Output

- customers_curated

---

## machine_learning_curated.py

Creates the final machine-learning-ready dataset by combining accelerometer and step trainer data using timestamps.

### Transformation Logic

```sql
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
```

### Output

- machine_learning_curated

---

# Athena Validation

Athena was used to:

- Query landing zone tables
- Query trusted zone tables
- Query curated zone tables
- Validate row counts
- Validate transformation logic
- Verify filtering conditions

---

# Expected Row Counts

| Table | Expected Count |
|------|------|
| customer_landing | 956 |
| accelerometer_landing | 81273 |
| step_trainer_landing | 28680 |
| customer_trusted | 482 |
| accelerometer_trusted | 40981 |
| customers_curated | 482 |
| step_trainer_trusted | 14460 |
| machine_learning_curated | 43681 |

---

# Project Files

## SQL Scripts

```text
DDL/
├── customer_landing.sql
├── accelerometer_landing.sql
├── step_trainer_landing.sql
├── customer_trusted.sql
├── accelerometer_trusted.sql
├── customers_curated.sql
├── step_trainer_trusted.sql
├── machine_learning_curated.sql
└── Row_count.sql
```

---

## Glue PySpark Jobs

```text
GlueJobs/
├── customer_landing_to_trusted.py
├── accelerometer_landing_to_trusted_zone.py
├── customer_trusted_to_curated.py
├── Trainer_landing_to_trusted.py
└── machine_learning_curated.py
```

---

## Screenshots

```text
Screenshots/
├── row_counts.png
├── customer_landing_nulls.png
├── customer_trusted_no_nulls.png
```

---

# Key Learnings

- Building AWS-based lakehouse architectures
- Working with AWS Glue and PySpark
- Querying data using Amazon Athena
- Implementing ETL pipelines
- Performing data sanitization and filtering
- Joining IoT and customer datasets
- Creating machine-learning-ready datasets

---

# Final Outcome

A complete AWS lakehouse analytics pipeline was successfully implemented that:

- Ingests raw JSON data into S3
- Processes and sanitizes sensitive customer information
- Creates trusted and curated datasets
- Generates a final machine-learning-ready dataset for STEDI analytics

---
