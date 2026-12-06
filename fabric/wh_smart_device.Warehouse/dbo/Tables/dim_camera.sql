CREATE TABLE [dbo].[dim_camera] (
    [Camera_ID]         INT            NULL,
    [Camera_Resolution] VARCHAR (8000) NULL,
    [Effective_Pixel]   VARCHAR (8000) NULL,
    [Image_Format]      VARCHAR (8000) NULL,
    [Video_Recording]   VARCHAR (8000) NULL,
    [flash]             VARCHAR (8000) NULL,
    [Ingestion_date]    DATETIME2 (6)  NULL,
    [file_date]         VARCHAR (8000) NULL
);


GO