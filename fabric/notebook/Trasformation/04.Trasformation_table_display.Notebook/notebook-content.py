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

# ### Paso 1 -  Leer la tbla model usando sqpar.sql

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

display_df=spark.sql("SELECT * from lh_silver.dbo.display")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 2 - Eliminar la columna enviroment y trasformal la columnas refreshed rate

# CELL ********************

from pyspark.sql.functions import col
display_dropped_column_df=display_df.drop(col("enviroment"))
display_final_df=display_dropped_column_df.na.fill({"refresh_rate":"unknown"})
display(display_final_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 3 - Escribir los datos en LH-gold

# CELL ********************

cargar_tabla(df_input= display_final_df,
     tabla_output = "lh_gold.dbo.dim_display",
     claves       = ["Display_ID"])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM lh_gold.dbo.dim_display
# MAGIC limit 5

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
