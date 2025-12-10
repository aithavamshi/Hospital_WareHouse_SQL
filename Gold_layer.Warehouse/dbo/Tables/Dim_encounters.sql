CREATE TABLE [dbo].[Dim_encounters] (

	[Encounter_key] int NOT NULL, 
	[ENCOUNTERCLASS] varchar(80) NULL, 
	[CODE] bigint NULL, 
	[DESCRIPTION] varchar(80) NULL, 
	[REASONCODE] bigint NULL, 
	[REASONDESCRIPTION] varchar(80) NULL
);