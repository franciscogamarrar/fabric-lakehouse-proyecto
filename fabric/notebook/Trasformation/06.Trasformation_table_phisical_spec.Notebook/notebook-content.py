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

PS_df=spark.sql("SELECT * from lh_silver.dbo.phisical_spec")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

PS_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 2 - Eliminar la columna enviroment y trasformal la columnas refreshed rate

# CELL ********************

from pyspark.sql.functions import col
PS_dropped_column_df=PS_df.drop(col("environment"))
PS_final_df=PS_dropped_column_df.replace("","unknown")
display(PS_final_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ### Paso 3 - Escribir los datos en LH-gold

# CELL ********************

cargar_tabla(df_input= PS_final_df,
     tabla_output = "lh_gold.dbo.dim_physical_spec",
     claves       = ["physical_spec_ID", "file_date"])
  

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM lh_gold.dbo.dim_physical_spec
# MAGIC limit 5

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
