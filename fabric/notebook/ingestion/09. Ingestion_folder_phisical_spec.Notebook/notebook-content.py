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

# #### Parte 1 -Leer los csv usando DatFrameReader de Pyspark

# CELL ********************

#p_file_date="2025-07-07"
#p_enviroment="Development"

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

%run Configuration

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.types import StructType, StructField, IntegerType, StringType

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#  name_validation
#path=f"{Bronze_folder_path}/{p_file_date}/physical_specs/physical_specs_1.json"
#print(notebookutils.fs.head(path, 1000))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

PS_schema=StructType(fields=[
               StructField("PhysicalSpecID", IntegerType(), False),
               StructField("Width",StringType(), True),
               StructField("Height",StringType(), True),
               StructField("Depth",StringType(), True),
               StructField("BoundingVolume",StringType(), True),
               StructField("Mass",StringType(), True),
               StructField("RAMCapacity",StringType(), True),
               StructField("NonVolatileMemoryCapacity",StringType(), True),
               StructField("CellularController",StringType(), True),
               StructField("NominalBatteryCapacity",StringType(), True),
               StructField("EstimatedBatteryLife",StringType(), True)
               ])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

"""
Nota: al finaldel path anyerior se le agrgo /display_*.csv. Esto se hace para que cuando lea la carpeta 
lea todo lo que tiene en el nonre del archivo la plabra "display" y que se csv. Tambien consideral que si
coloco solo *.csv esto solo leera todos los arcivos que son csv
"""
d=f"{Bronze_folder_path}/{p_file_date}/physical_specs/physical_specs_*.json"
PS_df=spark.read.schema(PS_schema).json(d, multiLine=True)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(PS_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(PS_df.count())
### Esto lo hice para validar, me fui a os tres archivos conte las lineas y me dio 1000. 
### eso quiere decir que esto esta bien

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 2 - Reanombrar y añadir las columnas requeridas 

# CELL ********************

from pyspark.sql.functions import current_timestamp , lit
from pyspark.sql.functions import col

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

PS_modified_df= add_ingestion_date(PS_df).withColumnRenamed("PhysicalSpecID","physical_spec_ID") \
            .withColumnRenamed("Width","width") \
            .withColumnRenamed("Height","height") \
            .withColumnRenamed("Depth","depth") \
            .withColumnRenamed("Mass","mass") \
            .withColumnRenamed("RAMCapacity","ram_capacity") \
            .withColumnRenamed("CellularController","controller") \
            .withColumnRenamed("NominalBatteryCapacity","battery_capacity") \
            .withColumn("environment",lit(p_environment)) \
            .withColumn("file_date",lit(p_file_date)) \
            .drop(col("CellularController"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(PS_modified_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 3 - Eliminacion de las columnas especificadas

# CELL ********************

from pyspark.sql.functions import col

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

PS_final_df=PS_modified_df.drop(col("BoundingVolume"),col("NonVolatileMemoryCapacity"),col("EstimatedBatteryLife"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(PS_final_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DROP TABLE IF EXISTS phisical_spec

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

PS_final_df.write.format("delta").mode("overwrite").saveAsTable("phisical_spec")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC select * from phisical_spec
# MAGIC limit 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
