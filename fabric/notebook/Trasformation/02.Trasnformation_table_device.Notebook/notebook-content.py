# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "7b0c809c-c038-44e1-808c-630ea32e398c",
# META       "default_lakehouse_name": "lh_gold",
# META       "default_lakehouse_workspace_id": "0989e84d-4c4c-41e6-9818-98a2b98f0d0a",
# META       "known_lakehouses": [
# META         {
# META           "id": "7b0c809c-c038-44e1-808c-630ea32e398c"
# META         },
# META         {
# META           "id": "649efd89-6349-4efb-af00-a55b194d90bd"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# ### Paso 1 - Levantar los datos de la tabla device

# CELL ********************

device_df=spark.sql("SELECT * FROM lh_silver.dbo.device")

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

# CELL ********************

from pyspark.sql.functions import col


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

device_final_df=device_df.drop(col("Enviroment"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(device_final_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Escribir los datos en el lg_gold particionado

# CELL ********************

from delta.tables import DeltaTable
from pyspark.sql import Window, functions as F

tabla = "lh_gold.dbo.fact_device"   # nombre completo, no depende del lakehouse por defecto

# NUEVO 1: saco filas sin clave
src_df = device_final_df.filter(F.col("Device_ID").isNotNull() & F.col("file_date").isNotNull())

# NUEVO 2: si un device viene dos veces el mismo día, me quedo con el último estado
w = Window.partitionBy("Device_ID", "file_date").orderBy(F.col("Status_updated").desc())
src_df = src_df.withColumn("rn", F.row_number().over(w)).filter("rn = 1").drop("rn")

if spark.catalog.tableExists(tabla):                      # CAMBIO: API pública
    deltaTableDevice = DeltaTable.forName(spark, tabla)   # CAMBIO: por nombre, no por ruta

    deltaTableDevice.alias("tgt") \
        .merge(
            src_df.alias("src"),
            "tgt.Device_ID = src.Device_ID AND tgt.file_date = src.file_date"
        ) \
        .whenMatchedUpdateAll(condition="NOT (tgt.Status <=> src.Status)") \
        .whenNotMatchedInsertAll() \
        .execute()
else:
    src_df.write.format("delta") \
        .mode("overwrite") \
        .partitionBy("file_date") \
        .saveAsTable(tabla)                               # CAMBIO: nombre completo

# NUEVO 3: ver qué hizo esta corrida
hist = DeltaTable.forName(spark, tabla).history(1)

resumen = hist.select(
    F.lit(tabla).alias("tabla"),                                         # NUEVO: qué tabla se cargó
    "version",
    "timestamp",
    "operation",
    F.col("operationMetrics")["numTargetRowsInserted"].alias("insertadas"),
    F.col("operationMetrics")["numTargetRowsUpdated"].alias("actualizadas"),
    F.col("operationMetrics")["numOutputRows"].alias("filas_escritas")
)

resumen.write.format("delta").mode("append").saveAsTable("lh_gold.dbo.log_cargas")   # NUEVO: tabla única

display(resumen)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM fact_device
# MAGIC LIMIT 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Usando ahora la funcion creada

# CELL ********************

%run common_function

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

 cargar_tabla(
     df_input      = device_final_df,
     tabla_output  = "lh_gold.dbo.fact_device",
     claves        = ["Device_ID", "file_date"],
     col_orden     = "Status_updated",
     cols_cambio   = ["Status"],
     col_particion = "file_date"
 )

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
