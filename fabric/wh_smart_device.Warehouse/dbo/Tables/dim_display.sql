CREATE TABLE [dbo].[dim_display] (
    [Display_ID]     INT            NULL,
    [resolution]     VARCHAR (8000) NULL,
    [color_depth]    VARCHAR (8000) NULL,
    [illumation]     VARCHAR (8000) NULL,
    [refresh_rate]   VARCHAR (8000) NULL,
    [Ingestion_date] DATETIME2 (6)  NULL,
    [file_date]      VARCHAR (8000) NULL
);


GO