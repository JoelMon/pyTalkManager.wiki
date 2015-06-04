# SQL Schema for pyTalkManager 1.0
This was the original state of the SQLite database schema for pyTalkManager 1.0
The schema has changed slightly since then.

## Image Representation of the Schema
[![pyTalkManager SQLite Schema - Screenshot from 2014-11-12 13:54:47](https://raw.githubusercontent.com/wiki/TheoDevelopers/pyTalkManager/images/SQLiteSchema.png)](https://raw.githubusercontent.com/wiki/TheoDevelopers/pyTalkManager/images/SQLiteSchema.png)

## SQL Schema
```sql
DROP TABLE IF EXISTS "Assignment";
CREATE TABLE Assignment (
                                              id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                              speaker INTEGER NOT NULL,
                                              talk INTEGER NOT NULL,
                                              congregation INTEGER NOT NULL,
                                              chairman INTEGER NOT NULL,
                                              hospitality INTEGER NOT NULL,
                                              date DATETIME NOT NULL,
                                              FOREIGN KEY(speaker) REFERENCES Brother(id),
                                              FOREIGN KEY(talk) REFERENCES Talk(id),
                                              FOREIGN KEY(congregation) REFERENCES Congregation(id),
                                              FOREIGN KEY(chairman) REFERENCES Brother(id),
                                              FOREIGN KEY(hospitality) REFERENCES Hospitality(id)
                                              );
DROP TABLE IF EXISTS "Brother";
CREATE TABLE Brother (
                                           id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                           first_name TEXT NOT NULL,
                                           middle_name TEXT,
                                           last_name TEXT NOT NULL,
                                           email TEXT,
                                           phone TEXT NOT NULL,
                                           congregation NUMERIC NOT NULL,
                                           responsibility TEXT NOT NULL,
                                           speaker BOOL NOT NULL DEFAULT 0,
                                           chairman BOOL NOT NULL DEFAULT 0,
                                           coordinator BOOL NOT NULL DEFAULT 0,
                                           note BLOB,
                                           FOREIGN KEY(congregation) REFERENCES Congregation(id)
                                           );
DROP TABLE IF EXISTS "Congregation";
CREATE TABLE Congregation (
                                           id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                           name TEXT NOT NULL,
                                           phone TEXT,
                                           email TEXT,
                                           street TEXT NOT NULL,
                                           city TEXT NOT NULL,
                                           state TEXT NOT NULL,
                                           zip NUMERIC NOT NULL,
                                           long NUMERIC,
                                           lat NUMERIC,
                                           note BLOB
                                           );
DROP TABLE IF EXISTS "Hospitality";
CREATE TABLE Hospitality (
                                               id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                               name TEXT NOT NULL,
                                               note TEXT
                                               );
DROP TABLE IF EXISTS "SpeakerTalk";
CREATE TABLE SpeakerTalk (
                                               id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                               title INTEGER NOT NULL,
                                               speaker INTEGER NOT NULL,
                                               FOREIGN KEY(title) REFERENCES Talk(id)
                                               FOREIGN KEY(speaker) REFERENCES Brother(id)
                                               );
DROP TABLE IF EXISTS "Talk";
CREATE TABLE Talk (
                                        id INTEGER PRIMARY KEY NOT NULL UNIQUE,
                                        title TEXT NOT NULL,
                                        subject TEXT
                                        );
```
