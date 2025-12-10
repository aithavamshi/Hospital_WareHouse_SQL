# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "f60d8cf8-2f11-4c8e-9e6d-d0574a1f54e8",
# META       "default_lakehouse_name": "Silver_layer",
# META       "default_lakehouse_workspace_id": "397c0446-3da7-4a40-9bec-804217aa3b0c",
# META       "known_lakehouses": [
# META         {
# META           "id": "f60d8cf8-2f11-4c8e-9e6d-d0574a1f54e8"
# META         },
# META         {
# META           "id": "07bf7650-93b3-46c9-a84b-05571cc453a2"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC create SCHEMA silver
# MAGIC 
# MAGIC 


# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC 
# MAGIC create table silver_encounters 
# MAGIC (
# MAGIC Id VARCHAR(80),	
# MAGIC START DATE,	
# MAGIC STOP DATE,	
# MAGIC PATIENT VARCHAR(80),
# MAGIC ORGANIZATION VARCHAR(80),	
# MAGIC PAYER VARCHAR(80),
# MAGIC ENCOUNTERCLASS VARCHAR(80),	
# MAGIC CODE INT,	
# MAGIC DESCRIPTION VARCHAR(80),	
# MAGIC BASE_ENCOUNTER_COST FLOAT,
# MAGIC TOTAL_CLAIM_COST FLOAT,	
# MAGIC PAYER_COVERAGE FLOAT,	
# MAGIC REASONCODE BIGINT,
# MAGIC REASONDESCRIPTION VARCHAR(80)
# MAGIC )
# MAGIC 


# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC drop table Silver_Layer.silver_encounters 

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC insert into silver_encounters 
# MAGIC select 
# MAGIC Id,	
# MAGIC START,	
# MAGIC STOP,	
# MAGIC PATIENT,
# MAGIC ORGANIZATION,	
# MAGIC PAYER,
# MAGIC ENCOUNTERCLASS,	
# MAGIC CODE,	
# MAGIC DESCRIPTION,	
# MAGIC BASE_ENCOUNTER_COST,
# MAGIC TOTAL_CLAIM_COST,	
# MAGIC PAYER_COVERAGE,	
# MAGIC COALESCE(REASONCODE,0) AS REASONCODE,	
# MAGIC COALESCE(REASONDESCRIPTION,'NA') AS REASONDESCRIPTION
# MAGIC from Bronze.encounters

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC CREATE TABLE silver_patients(
# MAGIC     Id VARCHAR(80) ,
# MAGIC     BIRTHDATE DATE,
# MAGIC     DEATHDATE DATE,
# MAGIC     PREFIX VARCHAR(80),
# MAGIC     FIRST VARCHAR(80),
# MAGIC     LAST VARCHAR(80),
# MAGIC     SUFFIX VARCHAR(80),
# MAGIC     MAIDEN VARCHAR(80),
# MAGIC     MARITAL VARCHAR(80),
# MAGIC     RACE VARCHAR(80),
# MAGIC     ETHNICITY VARCHAR(80),
# MAGIC     GENDER VARCHAR(80),
# MAGIC     BIRTHPLACE VARCHAR(80),
# MAGIC     ADDRESS VARCHAR(80),
# MAGIC     CITY VARCHAR(80),
# MAGIC     STATE VARCHAR(80),
# MAGIC     COUNTY VARCHAR(80),
# MAGIC     ZIP INT,
# MAGIC     LAT FLOAT,
# MAGIC     LON float
# MAGIC )

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC truncate table silver_patients

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC insert into silver_patients 
# MAGIC SELECT
# MAGIC    Id,
# MAGIC     to_date(BIRTHDATE, 'dd-MM-yyyy') AS BIRTHDATE,
# MAGIC     to_date(DEATHDATE, 'dd-MM-yyyy') AS DEATHDATE,
# MAGIC     PREFIX ,
# MAGIC     FIRST,
# MAGIC     LAST ,
# MAGIC     COALESCE(SUFFIX,'NA') AS SUFFIX ,
# MAGIC     COALESCE(MAIDEN,'NA') AS MAIDEN,
# MAGIC     COALESCE(MARITAL,'NA') AS MARITAL, 
# MAGIC     RACE ,
# MAGIC     ETHNICITY ,
# MAGIC     GENDER,
# MAGIC     BIRTHPLACE,
# MAGIC     ADDRESS ,
# MAGIC     CITY ,
# MAGIC     STATE,
# MAGIC     COUNTY ,
# MAGIC     COALESCE(ZIP,0) AS ZIP,
# MAGIC     LAT ,
# MAGIC     LON
# MAGIC  from  Bronze.patients

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC create table silver_organizations(
# MAGIC     Id VARCHAR(80),
# MAGIC     NAME varchar(80),
# MAGIC     ADDRESS VARCHAR(80),
# MAGIC     CITY VARCHAR(80),
# MAGIC     STATE VARCHAR(80),
# MAGIC     ZIP INT,
# MAGIC     LAT FLOAT,
# MAGIC     LON float
# MAGIC )

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC insert into silver_organizations 
# MAGIC select
# MAGIC     Id,
# MAGIC     NAME ,
# MAGIC     ADDRESS,
# MAGIC     CITY,
# MAGIC     STATE,
# MAGIC     ZIP,
# MAGIC     LAT,
# MAGIC     LON 
# MAGIC     
# MAGIC FROM Bronze.organizations

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC Create table silver_payers (
# MAGIC     Id VARCHAR(80),
# MAGIC     NAME varchar(80),
# MAGIC     ADDRESS VARCHAR(80),
# MAGIC     CITY VARCHAR(80),
# MAGIC     STATE_HEADQUARTERED VARCHAR(80),
# MAGIC     ZIP INT,
# MAGIC     PHONE VARCHAR(80)
# MAGIC )

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC insert into silver_payers 
# MAGIC SELECT
# MAGIC     Id,
# MAGIC     NAME,
# MAGIC     COALESCE(ADDRESS,'NA') AS ADDRESS,
# MAGIC     COALESCE(CITY,'NA') AS CITY,
# MAGIC     COALESCE(STATE_HEADQUARTERED,'NA') AS STATE_HEADQUARTERED,
# MAGIC     COALESCE(ZIP,'00000') AS ZIP,
# MAGIC     COALESCE(PHONE,'000-0000-0000') AS PHONE
# MAGIC FROM Bronze.payers

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC create TABLE silver_procedures ( 
# MAGIC START Date,
# MAGIC STOP Date,
# MAGIC PATIENT Varchar(80),
# MAGIC ENCOUNTER varchar(80),
# MAGIC CODE BIGINT,
# MAGIC DESCRIPTION varchar(200),
# MAGIC BASE_COST int,
# MAGIC REASONCODE BIGINT,
# MAGIC REASONDESCRIPTION VARCHAR(80))

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC insert into silver_procedures
# MAGIC select 
# MAGIC s AS START,
# MAGIC STOP ,
# MAGIC PATIENT,
# MAGIC ENCOUNTER ,
# MAGIC CODE ,
# MAGIC DESCRIPTION ,
# MAGIC BASE_COST ,
# MAGIC COALESCE(REASONCODE ,'0000') AS REASONCODE,
# MAGIC COALESCE(REASONDESCRIPTION,'NA') AS REASONDESCRIPTION
# MAGIC FROM Bronze.procedures

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
