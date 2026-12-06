CREATE TABLE [dbo].[dim_connectivity] (
    [Connectivity_ID] INT            NULL,
    [usb]             VARCHAR (8000) NULL,
    [usb_connector]   VARCHAR (8000) NULL,
    [Bluetooth]       VARCHAR (8000) NULL,
    [nfc]             VARCHAR (8000) NULL,
    [sim_card_slot]   VARCHAR (8000) NULL,
    [Ingestion_date]  DATETIME2 (6)  NULL,
    [file_date]       VARCHAR (8000) NULL
);


GO