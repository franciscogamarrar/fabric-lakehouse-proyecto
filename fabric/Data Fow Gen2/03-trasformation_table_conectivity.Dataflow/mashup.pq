[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "connectivity_DataDestination", IsNewTarget = true], Settings = [Kind = "Manual", AllowCreation = true, ColumnSettings = [Mappings = {[SourceColumnName = "Connectivity_ID", DestinationColumnName = "Connectivity_ID"], [SourceColumnName = "usb", DestinationColumnName = "usb"], [SourceColumnName = "usb_connector", DestinationColumnName = "usb_connector"], [SourceColumnName = "Bluetooth", DestinationColumnName = "Bluetooth"], [SourceColumnName = "nfc", DestinationColumnName = "nfc"], [SourceColumnName = "sim_card_slot", DestinationColumnName = "sim_card_slot"], [SourceColumnName = "Ingestion_date", DestinationColumnName = "Ingestion_date"], [SourceColumnName = "file_date", DestinationColumnName = "file_date"]}], DynamicSchema = true, UpdateMethod = [Kind = "Replace"], TypeSettings = [Kind = "Table"]]]}]
shared connectivity = let
  Source = Lakehouse.Contents([HierarchicalNavigation = null, EnableVorder = true, OutputMetadataRefresh = true]),
  #"Navigation 1" = Source{[workspaceId = "0989e84d-4c4c-41e6-9818-98a2b98f0d0a"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[lakehouseId = "649efd89-6349-4efb-af00-a55b194d90bd"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Id = "connectivity", ItemKind = "Table"]}[Data],
  #"Replaced value" = Table.ReplaceValue(#"Navigation 3", "", "unknown", Replacer.ReplaceValue, {"nfc", "sim_card_slot"}),
  #"Removed columns" = Table.RemoveColumns(#"Replaced value", {"enviroment"})
in
  #"Removed columns";
shared connectivity_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "0989e84d-4c4c-41e6-9818-98a2b98f0d0a"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "7b0c809c-c038-44e1-808c-630ea32e398c"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "dim_connectivity", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
