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
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# ### Leer la tabla de Hechos fact_device usando spark.sql

# CELL ********************

%run common_function

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

time_df=spark.sql("SELECT Released_Announced FROM lh_gold.dbo.fact_device")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql import functions as F

# 1. Mínimo y máximo de la fact
rango = spark.sql("""
    SELECT MIN(CAST(Released_Announced AS DATE)) AS min_fecha,
           MAX(CAST(Released_Announced AS DATE)) AS max_fecha
    FROM lh_gold.dbo.fact_device
""")
display(rango)   # chequeá que no salga null

# 2. Un día por fila
calendario_df = rango.select(
    F.explode(F.sequence("min_fecha", "max_fecha", F.expr("interval 1 day"))).alias("fecha")
)

# 3. Atributos
calendario_df = (calendario_df
    .withColumn("date_id",       F.date_format("fecha", "yyyyMMdd").cast("int"))
    .withColumn("anio",          F.year("fecha"))
    .withColumn("trimestre",     F.quarter("fecha"))
    .withColumn("mes",           F.month("fecha"))
    .withColumn("nombre_mes",    F.date_format("fecha", "MMMM"))
    .withColumn("anio_mes",      F.date_format("fecha", "yyyy-MM"))
    .withColumn("semana_anio",   F.weekofyear("fecha"))
    .withColumn("dia",           F.dayofmonth("fecha"))
    .withColumn("dia_semana",    F.dayofweek("fecha"))
    .withColumn("nombre_dia",    F.date_format("fecha", "EEEE"))
    .withColumn("es_fin_semana", F.dayofweek("fecha").isin(1, 7))
)

# 4. Escribir en gold
cargar_tabla(df_input     = calendario_df,
             tabla_output = "lh_gold.dbo.dim_date",
             claves       = ["date_id"])


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC     SELECT * from dim_date
# MAGIC     LIMIT 10

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC     SELECT * from log_cargas
# MAGIC     LIMIT 20

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
