CREATE TABLE [dbo].[dim_category] (
    [Category_ID]     INT            NULL,
    [Device_Category] VARCHAR (8000) NULL,
    [Ingestion_date]  DATETIME2 (6)  NULL,
    [file_date]       VARCHAR (8000) NULL
);


GO