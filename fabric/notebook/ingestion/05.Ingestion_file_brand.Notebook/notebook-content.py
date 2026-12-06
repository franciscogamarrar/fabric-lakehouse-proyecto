# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "649efd89-6349-4efb-af00-a55b194d90bd",
# META       "default_lakehouse_name": "lh_silver",
# META       "default_lakehouse_workspace_id": "0989e84d-4c4c-41e6-9818-98a2b98f0d0a",
# META       "known_lakehouses": [
# META         {
# META           "id": "1eabca17-7cd3-49af-94f4-6996d9856069"
# META         },
# META         {
# META           "id": "649efd89-6349-4efb-af00-a55b194d90bd"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# #### Paso 1 -  Leer el archivo JSON USando DataFrameReader de spark


# CELL ********************

#p_file_date="2025-07-07"
#p_enviroment="Development"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

%run Configuration

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

%run common_function

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

brand_schema= "BrandID INT, Brand String, HardwareDesigner STRING, \
                Manufacturer STRING"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

d=f"{Bronze_folder_path}/{p_file_date}/brand.json"
brand_df=spark.read.schema(brand_schema).json(d)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(brand_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

brand_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 2 - Cambiar el nombre de las columnas y añadir Ingestion _Date y Enviorment

# CELL ********************

from pyspark.sql.functions import current_timestamp, lit

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

brand_final_df=add_ingestion_date(brand_df) \
                .withColumnRenamed("BrandID","Brand_ID") \
                .withColumnRenamed("Brand","brand") \
                .withColumnRenamed("HardwareDesigner","Hardware_Designer") \
                .withColumnRenamed("Manufacturer","manufacturer") \
                .withColumn("Enviroment",lit(p_environment))\
                .withColumn("file_date",lit(p_file_date)) 


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(brand_final_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 3 - Escribir la Salida en formato Delta

# CELL ********************

# MAGIC %%sql
# MAGIC DROP TABLE IF EXISTS brand

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

brand_final_df.write.format("delta").mode("overwrite").saveAsTable("brand")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC select * from brand
# MAGIC limit 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
