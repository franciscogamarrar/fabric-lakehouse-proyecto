# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

from pyspark.sql.functions import current_timestamp
def add_ingestion_date(input_df):

    output_df=input_df.withColumn("Ingestion_date", current_timestamp())
    return output_df

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from delta.tables import DeltaTable
from pyspark.sql import Window, functions as F


def registrar_log(tabla_output):
    hist = DeltaTable.forName(spark, tabla_output).history(1)

    resumen = hist.select(
        F.lit(tabla_output).alias("tabla"),
        "version",
        "timestamp",
        "operation",
        F.col("operationMetrics")["numTargetRowsInserted"].alias("insertadas"),
        F.col("operationMetrics")["numTargetRowsUpdated"].alias("actualizadas"),
        F.col("operationMetrics")["numOutputRows"].alias("filas_escritas")
    )

    resumen.write.format("delta").mode("append").option("overwriteSchema", "true").saveAsTable("lh_gold.dbo.log_cargas")
    display(resumen)


def cargar_tabla(df_input, tabla_output, claves, col_orden=None, cols_cambio=None, col_particion=None):

    # 1. Saco filas sin clave
    df_output = df_input
    for c in claves:
        df_output = df_output.filter(F.col(c).isNotNull())

    # 2. Una sola fila por clave
    if col_orden:
        w = Window.partitionBy(*claves).orderBy(F.col(col_orden).desc())
        df_output = df_output.withColumn("rn", F.row_number().over(w)).filter("rn = 1").drop("rn")
    else:
        df_output = df_output.dropDuplicates(claves)

    # 3. Qué columnas comparar para decidir si actualizo
    if cols_cambio is None:
        cols_cambio = [c for c in df_output.columns if c not in claves and c != "Ingestion_date"]

    # 4. Primera vez: creo la tabla
    if not spark.catalog.tableExists(tabla_output):
        writer = df_output.write.format("delta").mode("overwrite").option("overwriteSchema", "true")
        if col_particion:
            writer = writer.partitionBy(col_particion)
        writer.saveAsTable(tabla_output)

    # 5. Siguientes veces: MERGE
    else:
        cond_claves = " AND ".join(f"tgt.{c} = src.{c}" for c in claves)
        cond_cambio = " OR ".join(f"NOT (tgt.{c} <=> src.{c})" for c in cols_cambio)

        DeltaTable.forName(spark, tabla_output).alias("tgt") \
            .merge(df_output.alias("src"), cond_claves) \
            .whenMatchedUpdateAll(condition=cond_cambio) \
            .whenNotMatchedInsertAll() \
            .execute()

    # 6. Log de la carga
    registrar_log(tabla_output)


# ---------------- EJEMPLOS DE USO ----------------

# Fact: clave compuesta, orden por fecha de estado, solo compara Status, particionada
# cargar_tabla(
#     df_input      = device_final_df,
#     tabla_output  = "lh_gold.dbo.fact_device",
#     claves        = ["Device_ID", "file_date"],
#     col_orden     = "Status_updated",
#     cols_cambio   = ["Status"],
#     col_particion = "file_date"
# )

# Dimensión: solo clave, compara todas las columnas, sin partición
# cargar_tabla(
#     df_input     = brand_final_df,
#     tabla_output = "lh_gold.dbo.dim_brand",
#     claves       = ["Brand_ID"]
# )

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
