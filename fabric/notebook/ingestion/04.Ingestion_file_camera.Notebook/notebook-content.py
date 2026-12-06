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

camera_schema= "CameraID INT, CameraResolution String, NumberOfEffectivePixel STRING, \
                Aperture STRING, Zoom STRING, RecordableImageFormat STRING, \
                VideoRecording STRING, Flash STRING"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

d=f"{Bronze_folder_path}/{p_file_date}/camera.json"
camera_df=spark.read.schema(camera_schema).json(d)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(camera_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

camera_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 2 - Eliminar colimnas no deseadas

# CELL ********************

### Forma0
from pyspark.sql.functions import col
camera_dropped_df=camera_df.drop(col("Aperture"),col("Zoom"))
"""
Otras formas de hacerlo:

forma1:
camera_dropped_df=camera_df.drop(camera_df["Aperture"],camera_df["Zoom"])

forma2:
camera_dropped_df=camera_df.drop("Aperture","Zoom")

la razon por la cual se usa la forma0 cero en este caso es porque permite el uso de otras 
funciones

"""

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(camera_dropped_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 3 - Cambiar el nombre de las columnas y añadir Ingestion _Date y Enviorment

# CELL ********************

from pyspark.sql.functions import  lit

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

camera_final_df=add_ingestion_date(camera_dropped_df) \
                .withColumnRenamed("CameraID","Camera_ID") \
                .withColumnRenamed("CameraResolution","Camera_Resolution") \
                .withColumnRenamed("NumberOfEffectivePixel","Effective_Pixel") \
                .withColumnRenamed("RecordableImageFormat","Image_Format") \
                .withColumnRenamed("VideoRecording","Video_Recording") \
                .withColumnRenamed("Flash","flash") \
                .withColumn("Enviroment",lit(p_environment)) \
                .withColumn("file_date",lit(p_file_date))   

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(camera_final_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Paso 4 - Escribir la Salida en formato Delta

# CELL ********************

# MAGIC %%sql
# MAGIC DROP TABLE IF EXISTS camera

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

camera_final_df.write.format("delta").mode("overwrite").saveAsTable("camera")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC select * from camera
# MAGIC limit 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
