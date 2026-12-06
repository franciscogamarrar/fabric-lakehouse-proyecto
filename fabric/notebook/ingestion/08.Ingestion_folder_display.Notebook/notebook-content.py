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

display_schema=StructType(fields=[
               StructField("DisplayID", IntegerType(), False),
               StructField("DisplayHole",StringType(), True),
               StructField("DisplayDiagonal",StringType(), True),
               StructField("Resolution",StringType(), True),
               StructField("DisplayType",StringType(), True),
               StructField("DisplayColorDepth",StringType(), True),
               StructField("DisplayIllumination",StringType(), True),
               StructField("DisplayRefreshRate",StringType(), True)
               ])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

d=f"{Bronze_folder_path}/{p_file_date}/display/display_*.csv"
"""
Nota: al finaldel path anyerior se le agrgo /display_*.csv. Esto se hace para que cuando lea la carpeta 
lea todo lo que tiene en el nonre del archivo la plabra "display" y que se csv. Tambien consideral que si
coloco solo *.csv esto solo leera todos los arcivos que son csv
"""
display_df=spark.read \
                .option("header",True) \
                .option("delimiter",";") \
                .schema(display_schema) \
                .csv(d) 

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(display_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(display_df.count())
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

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display_modified_df= add_ingestion_date(display_df).withColumnRenamed("DisplayID","Display_ID") \
            .withColumnRenamed("Resolution","resolution") \
            .withColumnRenamed("DisplayColorDepth","color_depth") \
            .withColumnRenamed("DisplayIllumination","illumation") \
            .withColumnRenamed("DisplayRefreshRate","refresh_rate") \
            .withColumn("enviroment",lit(p_environment)) \
            .withColumn("file_date",lit(p_file_date))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(display_modified_df.limit(5))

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

display_final_df=display_modified_df.drop(col("DisplayHole"),col("DisplayDiagonal"),col("DisplayType"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(display_final_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DROP TABLE IF EXISTS  display

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display_final_df.write.format("delta").mode("overwrite").saveAsTable("display")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC select * from display
# MAGIC limit 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
