CREATE TABLE [dbo].[dim_model] (
    [Model_ID]       INT            NULL,
    [Category_ID]    INT            NULL,
    [Model]          VARCHAR (8000) NULL,
    [Code_name]      VARCHAR (8000) NULL,
    [Ingestion_date] DATETIME2 (6)  NULL,
    [File_date]      VARCHAR (8000) NULL
);


GO