CREATE TABLE [dbo].[Fact_Encounters] (

	[Fact_Encounter_key] int NOT NULL, 
	[Id] varchar(80) NULL, 
	[START] date NULL, 
	[STOP] date NULL, 
	[BASE_ENCOUNTER_COST] float NULL, 
	[TOTAL_CLAIM_COST] float NULL, 
	[PAYER_COVERAGE] float NULL, 
	[organization_key] int NULL, 
	[patient_key] int NULL, 
	[payers_key] int NULL, 
	[Encounterclass_key] int NULL, 
	[Encounter_ReasonCode_Key] int NULL, 
	[Encounter_Code_Key] int NULL
);