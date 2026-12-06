[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "oprating_system_DataDestination", IsNewTarget = true], Settings = [Kind = "Manual", AllowCreation = true, ColumnSettings = [Mappings = {[SourceColumnName = "os_id", DestinationColumnName = "os_id"], [SourceColumnName = "platform", DestinationColumnName = "platform"], [SourceColumnName = "Ingestion_date", DestinationColumnName = "Ingestion_date"], [SourceColumnName = "file_date", DestinationColumnName = "file_date"]}], DynamicSchema = true, UpdateMethod = [Kind = "Replace"], TypeSettings = [Kind = "Table"]]]}]
shared oprating_system = let
  Source = Lakehouse.Contents([HierarchicalNavigation = null, EnableVorder = true, OutputMetadataRefresh = true]),
  #"Navigation 1" = Source{[workspaceId = "0989e84d-4c4c-41e6-9818-98a2b98f0d0a"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[lakehouseId = "649efd89-6349-4efb-af00-a55b194d90bd"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Id = "oprating_system", ItemKind = "Table"]}[Data],
  #"Removed columns" = Table.RemoveColumns(#"Navigation 3", {"enviroment"})
in
  #"Removed columns";
shared oprating_system_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "0989e84d-4c4c-41e6-9818-98a2b98f0d0a"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "7b0c809c-c038-44e1-808c-630ea32e398c"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "dim_oprating_system", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
