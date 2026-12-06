CREATE TABLE [dbo].[dim_brand] (
    [Brand_ID]          INT            NULL,
    [brand]             VARCHAR (8000) NULL,
    [Hardware_Designer] VARCHAR (8000) NULL,
    [manufacturer]      VARCHAR (8000) NULL,
    [Ingestion_date]    DATETIME2 (6)  NULL,
    [file_date]         VARCHAR (8000) NULL
);


GO