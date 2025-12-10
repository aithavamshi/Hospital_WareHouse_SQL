CREATE TABLE [dbo].[Dim_procedures] (

	[CODE] bigint NULL, 
	[REASONCODE] bigint NULL, 
	[DESCRIPTION] varchar(200) NULL, 
	[REASONDESCRIPTION] varchar(80) NULL, 
	[procedure_key] int NOT NULL
);