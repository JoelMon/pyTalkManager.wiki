# Road Map for 1.0

This is the road map for the development of pyTalkManager 1.0. Features and requirements will be documented on this page.

## Functional Requirements

- [ ] Data about individuals must be collected
  - [ ] Full Name
  - [ ] Contact Information
    - [ ] Phone number
    - [ ] Email address
  - [ ] Congregation
  - [ ] Responsibility within the congregation
    - [ ] Elder
    - [ ] MS
    - [ ] Publisher
  - [ ] List of Talks Prepared
  - [ ] Notes
- [x] Data about the congregation that must be collected
  - [x] Name
  - [x] Contact Information
    - [x] Phone number
    - [x] Email address - In many Sign Language congregations an email will be used for speakers to send their scriptures and/or pictures to be used during their talk.
  - [x] Address
  - [x] Geo Location - Used to [estimate distance](http://www.johndcook.com/python_longitude_latitude.html) from one location to another.
    - [x] Latitude
    - [x] Longitude
  - [x] Notes
- [ ] Data regarding movement of speakers
  - [ ] Record for local speakers:
    - [ ] Identity of speaker
    - [ ] Where are they going
    - [ ] Date of their assignment
    - [ ] Number and title of their talk
  - [ ] Record for invited speakers:
    - [ ] Identity of speaker
    - [ ] Name of their congregation
    - [ ] Date of their assignment
    - [ ] Number and title of their talk
- [ ] Data regarding specific events
    - [ ] Dates for Assemblies
    - [ ] Dates for CO visits
    - [ ] Dates for Memorial
    - [ ] Dates meeting will be canceled
- [ ] Method to output reports
  - [ ] Create talk schedule for congregation backboard
    - [ ] Reports should be created from templates the user can create or modify.
- [ ] Every edit made to the database must be documented with the following:
  - [ ] Name of the editor (the talk coordinator)
  - [ ] Date and Time the edit was made
- [ ] The talk coordinator making the edits to the database must be identified, information is saved in config.ini.

## Usability Requirements

- [ ] Documentation will be provided via the project's wiki.
  - [ ] pyTalkManager will suggest to the user to find help at the wiki
- [ ] The UI will have tool tips to aid CTC in understanding the tools

## Reliability Requirements

- [ ] Ability to export and import database and user config.ini file

## Performance Requirements

- [ ] Non at this moment

## Supportability Requirements

- [ ] Will be translated in future releases

## +

- [ ] Must use a relational database
- [ ] Must be cross platform
  - [ ] Linux
  - [ ] Mac OSX
  - [ ] Windows
