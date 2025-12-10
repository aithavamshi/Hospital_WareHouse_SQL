CREATE TABLE [dbo].[Dim_patients] (

	[patient_key] bigint NOT NULL, 
	[Id] varchar(80) NULL, 
	[BIRTHDATE] date NULL, 
	[DEATHDATE] date NULL, 
	[PREFIX] varchar(80) NULL, 
	[FIRST] varchar(80) NULL, 
	[LAST] varchar(80) NULL, 
	[SUFFIX] varchar(80) NULL, 
	[MAIDEN] varchar(80) NULL, 
	[MARITAL] varchar(80) NULL, 
	[RACE] varchar(80) NULL, 
	[ETHNICITY] varchar(80) NULL, 
	[GENDER] varchar(80) NULL, 
	[BIRTHPLACE] varchar(80) NULL, 
	[ADDRESS] varchar(80) NULL, 
	[CITY] varchar(80) NULL, 
	[STATE] varchar(80) NULL, 
	[COUNTY] varchar(80) NULL, 
	[ZIP] int NULL, 
	[LAT] float NULL, 
	[LON] float NULL
);