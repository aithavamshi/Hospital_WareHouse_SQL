CREATE TABLE [dbo].[Dim_organizations] (

	[organization_key] int NOT NULL, 
	[Id] varchar(80) NULL, 
	[NAME] varchar(80) NULL, 
	[ADDRESS] varchar(80) NULL, 
	[CITY] varchar(80) NULL, 
	[STATE] varchar(80) NULL, 
	[ZIP] int NULL, 
	[LAT] float NULL, 
	[LON] float NULL
);