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

# #### Leer el Archivo JSON usando el DataFrameReader de Pyspark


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

from pyspark.sql.types import StringType,StructField, IntegerType, StructType

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

op_system_schema= StructType(fields=[
        StructField("OSID", IntegerType(), False),
        StructField("Platform", StringType(), True),
        StructField("OperatingSystem", StringType(), True),
        StructField("SoftwareExtras", StringType(), True)
])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

d=f"{Bronze_folder_path}/{p_file_date}/operationg_system.json"
os_df=spark.read.schema(op_system_schema).json(d, multiLine=True)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(os_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 2 - renombrar y añadir columnas especificadas

# CELL ********************

from pyspark.sql.functions import current_timestamp, lit

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

os_modified_df=add_ingestion_date(os_df). withColumnRenamed("OSID","os_id") \
                 . withColumnRenamed("Platform","platform") \
                 . withColumn("enviroment", lit(p_environment)) \
                 . withColumn("file_date", lit(p_file_date))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(os_modified_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 3 -  Eliminar columnas no deseadas

# CELL ********************

from pyspark.sql.functions import col

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

os_final_df= os_modified_df.drop(col("OperatingSystem"), col("SoftwareExtras"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(os_final_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DROP TABLE IF EXISTS oprating_system

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

os_final_df.write.format("delta").mode("overwrite").saveAsTable("oprating_system")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC select * from oprating_system
# MAGIC limit 5

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
