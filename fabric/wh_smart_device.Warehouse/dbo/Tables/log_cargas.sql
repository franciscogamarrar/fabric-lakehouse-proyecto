CREATE TABLE [dbo].[log_cargas] (
    [tabla]          VARCHAR (8000) NULL,
    [version]        BIGINT         NULL,
    [timestamp]      DATETIME2 (6)  NULL,
    [operation]      VARCHAR (8000) NULL,
    [insertadas]     VARCHAR (8000) NULL,
    [actualizadas]   VARCHAR (8000) NULL,
    [filas_escritas] VARCHAR (8000) NULL
);


GO