CREATE TABLE [dbo].[Fact_Procedures] (

	[Fact_procedure_key] int NOT NULL, 
	[START] date NULL, 
	[STOP] date NULL, 
	[ENCOUNTER] varchar(80) NULL, 
	[BASE_COST] int NULL, 
	[Procedure_Reasondescription_key] int NULL, 
	[procedure_description_key] int NULL
);