# SQL Schema for pyTalkManager 1.0
This is the current state of the  SQL database schema for pyTalkManager 1.0

![SQL Schema of pyTalkManager](http://i.imgur.com/5iCn43F.png)
[Full size of the above image](http://i.imgur.com/5iCn43F.png)
```
-- Create Table: SpeakersTalks
--------------------------------------------------------------------------------
CREATE TABLE dbo.SpeakersTalks
(
	id INT NOT NULL IDENTITY(1, 1)
	,title INT NOT NULL 
	,speaker INT NOT NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.SpeakersTalks ADD CONSTRAINT
PK_SpeakersTalks PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Table: Talks
--------------------------------------------------------------------------------
CREATE TABLE dbo.Talks
(
	id INT NOT NULL IDENTITY(1, 1)
	,title VARCHAR(250) NOT NULL 
	,subject VARCHAR(250)  NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.Talks ADD CONSTRAINT
PK_Talks PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Table: Hospitality
--------------------------------------------------------------------------------
CREATE TABLE dbo.Hospitality
(
	id INT NOT NULL IDENTITY(1, 1)
	,group VARCHAR(250) NOT NULL 
	,notes VARCHAR(250)  NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.Hospitality ADD CONSTRAINT
PK_Hospitality PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Table: Brothers
--------------------------------------------------------------------------------
CREATE TABLE dbo.Brothers
(
	id INT NOT NULL IDENTITY(1, 1)
	,first_name VARCHAR(250) NOT NULL 
	,middle_name VARCHAR(250)  NULL 
	,last_name VARCHAR(250) NOT NULL 
	,email VARCHAR(250)  NULL 
	,phone INT  NULL 
	,congregation INT NOT NULL 
	,responsibility VARCHAR(250) NOT NULL 
	,speaker BIT NOT NULL 
	,chairman BIT NOT NULL 
	,coordinator BIT NOT NULL 
	,notes VARCHAR(250)  NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.Brothers ADD CONSTRAINT
PK_Brothers PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Table: Assignments
--------------------------------------------------------------------------------
CREATE TABLE dbo.Assignments
(
	id INT NOT NULL IDENTITY(1, 1)
	,speaker INT NOT NULL IDENTITY(1, 1)
	,talk INT NOT NULL IDENTITY(1, 1)
	,congregation INT NOT NULL 
	,chairman INT  NULL 
	,hospitality INT  NULL 
	,date DATETIME NOT NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.Assignments ADD CONSTRAINT
PK_Assignments PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Table: Congregations
--------------------------------------------------------------------------------
CREATE TABLE dbo.Congregations
(
	id INT NOT NULL IDENTITY(1, 1)
	,name VARCHAR(250) NOT NULL 
	,phone INT  NULL 
	,email VARCHAR(250)  NULL 
	,street VARCHAR(250)  NULL 
	,city VARCHAR(250)  NULL 
	,state VARCHAR(250)  NULL 
	,zip VARCHAR(250)  NULL 
	,long VARCHAR(250)  NULL 
	,lat VARCHAR(250)  NULL 
	,notes VARCHAR(250)  NULL 
)
ON [PRIMARY]
GO
ALTER TABLE dbo.Congregations ADD CONSTRAINT
PK_Congregations PRIMARY KEY CLUSTERED (id)
WITH(STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]



-- Create Foreign Key: SpeakersTalks.title -> Talks.id
ALTER TABLE [SpeakersTalks] ADD CONSTRAINT
[FK_SpeakersTalks_title_Talks_id]
FOREIGN KEY ([title])
REFERENCES [Talks] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Assignments.talk -> Talks.id
ALTER TABLE [Assignments] ADD CONSTRAINT
[FK_Assignments_talk_Talks_id]
FOREIGN KEY ([talk])
REFERENCES [Talks] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Assignments.congregation -> Congregations.id
ALTER TABLE [Assignments] ADD CONSTRAINT
[FK_Assignments_congregation_Congregations_id]
FOREIGN KEY ([congregation])
REFERENCES [Congregations] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Assignments.hospitality -> Hospitality.id
ALTER TABLE [Assignments] ADD CONSTRAINT
[FK_Assignments_hospitality_Hospitality_id]
FOREIGN KEY ([hospitality])
REFERENCES [Hospitality] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Assignments.chairman -> Brothers.id
ALTER TABLE [Assignments] ADD CONSTRAINT
[FK_Assignments_chairman_Brothers_id]
FOREIGN KEY ([chairman])
REFERENCES [Brothers] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: SpeakersTalks.speaker -> Brothers.id
ALTER TABLE [SpeakersTalks] ADD CONSTRAINT
[FK_SpeakersTalks_speaker_Brothers_id]
FOREIGN KEY ([speaker])
REFERENCES [Brothers] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Assignments.speaker -> Brothers.id
ALTER TABLE [Assignments] ADD CONSTRAINT
[FK_Assignments_speaker_Brothers_id]
FOREIGN KEY ([speaker])
REFERENCES [Brothers] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION



-- Create Foreign Key: Brothers.congregation -> Congregations.id
ALTER TABLE [Brothers] ADD CONSTRAINT
[FK_Brothers_congregation_Congregations_id]
FOREIGN KEY ([congregation])
REFERENCES [Congregations] ([id])
ON UPDATE NO ACTION
ON DELETE NO ACTION
```