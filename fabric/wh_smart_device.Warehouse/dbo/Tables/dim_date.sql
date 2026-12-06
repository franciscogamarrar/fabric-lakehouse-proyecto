CREATE TABLE [dbo].[dim_date] (
    [fecha]         DATE           NULL,
    [date_id]       INT            NULL,
    [anio]          INT            NULL,
    [trimestre]     INT            NULL,
    [mes]           INT            NULL,
    [nombre_mes]    VARCHAR (8000) NULL,
    [anio_mes]      VARCHAR (8000) NULL,
    [semana_anio]   INT            NULL,
    [dia]           INT            NULL,
    [dia_semana]    INT            NULL,
    [nombre_dia]    VARCHAR (8000) NULL,
    [es_fin_semana] BIT            NULL
);


GO