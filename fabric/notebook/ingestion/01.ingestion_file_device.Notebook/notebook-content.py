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

# ### Ingestion del archivo "Device.csv"

# MARKDOWN ********************

# ### Paso 1 - Leer el archivo CSV usando "DataframeReader" de Spark

# MARKDOWN ********************

# ##### En la carpeta Includes se encuentra el notebook configurationque tiene la siguinete variable  bronze_folder_path,es una variable %run "no,bre de la notebook", es este caso seria %run configuration. Lo mismo aplica a ñla funcion common_function que loque hace es agragar la columna ingestion Date que eso es una tarea repetitiva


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

# MARKDOWN ********************

# ##### 1.1 Valido los nombre de las olumnas en el CSV

# CELL ********************

path=f"{Bronze_folder_path}/{p_file_date}/device.csv"
df_raw = spark.read.option("header", True).csv(path)
print([repr(c) for c in df_raw.columns])
df_raw.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.types import StructType, StructField, IntegerType, DateType, StringType, TimestampType

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

device_schema = StructType(fields=[
StructField("DeviceID", IntegerType(), False),
StructField("BrandID", IntegerType(), True),
StructField("ModelID", IntegerType(), True),
StructField("DisplayID", IntegerType(), True),
StructField("CameraID", IntegerType(), True),
StructField("ConnectivityID", IntegerType(), True),
StructField("OSID", IntegerType(), True),
StructField("PhysicalSpecID", IntegerType(), True),
StructField("ReleasedYear", IntegerType(), True),
StructField("ReleasedAnnounced", DateType(), True),
StructField("Status",StringType(), True),
StructField("StatusUpdatedAt",TimestampType(), True)
])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

d=f"{Bronze_folder_path}/{p_file_date}/device.csv"
device_df=spark.read.csv(d, header=True, schema=device_schema)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(device_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

device_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 2 - Selecionar las columnas "Requeridas"

# CELL ********************

"""
### esta es una forma
excluir = ["ReleasedYear"]
device_selected_df = device_df.select([c for c in device_df.columns if c not in excluir])
display(device_selected_df)
"""

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

device_df.columns

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

### Esta otra forma es mejor yaque me permite usar funciones, sisolo quiero seleccionar 
### las columnaspuedo usar traquilamente el bloque anterior
from pyspark.sql.functions import col
device_selected_df=device_df.select(
    col("DeviceID"),
    col("BrandID"),
    col("ModelID"),
    col("DisplayID"),
    col("CameraID"),
    col("ConnectivityID"),
    col("OSID"),
    col("PhysicalSpecID"),
    col("ReleasedAnnounced"),
    col("Status"),
    col("StatusUpdatedAt")
)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 3 - Cambiar el nombre de las columnas segun lo "Requerido"

# CELL ********************

device_renamed_df=device_selected_df.withColumnsRenamed(
   {
    "DeviceID":"Device_ID",
    "BrandID":"Brand_ID",
    "ModelID":"Model_ID",
    "DisplayID":"Display_ID",
    "CameraID":"Camera_ID",
    "ConnectivityID":"Connectivity_ID",
    "OSID":"OS_ID",
    "PhysicalSpecID":"Physical_Spec_ID",
    "ReleasedAnnounced": "Released_Announced",
    "StatusUpdatedAt":"Status_updated"


   }
)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 4 - Agregar Columna Ingestion_date y Enviroment

# CELL ********************

""" 
esta forma de agragr las columna ingestion date es manual, pero como voy a usar la funcion creada al principio
esta no la uso pero la dejo como ejemplo para saber que exite otra forma
from pyspark.sql.functions import current_timestamp, lit
device_final_df=device_renamed_df.withColumn("Ingestion_date", current_timestamp()) \
                                 .withColumn("Enviroment", lit("Development" ))
display(device_final_df.limit(10))
"""

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import  lit
device_final_df=add_ingestion_date(device_renamed_df) \
                                 .withColumn("Enviroment", lit(p_enviroment )) \
                                 .withColumn("file_date", lit(p_file_date ))
                   

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 5 - Escribir datos en el Lakehouse en formato Delta

# CELL ********************

"""
-- DROP TABLE IF EXISTS device
/* se usa esto ya que como esta en modo overwrite cuando se trabaja con millones de registros
usualmente es muy lento ese modo, por tal motivo de dropea la tabla antes*/

/*
-- Para mejorar el ´prpoyeto cambie luego el drop por un overwrite directo, que en Delta es atómico:
-- overwriteSchema   # solo si cambia la estructura de columnas

Si la tabla no existe, la crea; si existe, la reemplaza sin dejarla nunca vacía ni rota. Y si después aplicás el MERGE incremental que estás viendo, tenés las dos versiones para comparar y contar en una entrevista: "el curso hacía drop y full refresh; yo lo cambié por overwrite atómico y después por un MERGE incremental". Eso muestra criterio propio, no solo que seguiste un tutorial.
*/
"""

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

device_final_df.write.format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable("device")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM device
# MAGIC limit 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
