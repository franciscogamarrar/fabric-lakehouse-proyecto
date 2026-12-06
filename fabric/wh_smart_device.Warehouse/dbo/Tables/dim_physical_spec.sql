CREATE TABLE [dbo].[dim_physical_spec] (
    [physical_spec_ID] INT            NULL,
    [width]            VARCHAR (8000) NULL,
    [height]           VARCHAR (8000) NULL,
    [depth]            VARCHAR (8000) NULL,
    [mass]             VARCHAR (8000) NULL,
    [ram_capacity]     VARCHAR (8000) NULL,
    [controller]       VARCHAR (8000) NULL,
    [battery_capacity] VARCHAR (8000) NULL,
    [Ingestion_date]   DATETIME2 (6)  NULL,
    [file_date]        VARCHAR (8000) NULL
);


GO