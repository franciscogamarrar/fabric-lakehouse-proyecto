CREATE TABLE [dbo].[fact_device] (
    [Device_ID]          INT            NULL,
    [Brand_ID]           INT            NULL,
    [Model_ID]           INT            NULL,
    [Display_ID]         INT            NULL,
    [Camera_ID]          INT            NULL,
    [Connectivity_ID]    INT            NULL,
    [OS_ID]              INT            NULL,
    [Physical_Spec_ID]   INT            NULL,
    [Released_Announced] DATE           NULL,
    [Status]             VARCHAR (8000) NULL,
    [Status_updated]     DATETIME2 (6)  NULL,
    [Ingestion_date]     DATETIME2 (6)  NULL,
    [file_date]          VARCHAR (2048) NULL
);


GO