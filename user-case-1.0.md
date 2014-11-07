# User cases for pyTalkManager 1.0
The following are user cases used for pyTalkManager 1.0


## CTC wants to add a brother to the system
Actors: CTC
Steps:

1. CTC clicks on the 'Brothers' button at the main window.

2. A dialog box opens showing a list of every individual already
   entered into the system. If nothing has been entered up to this
   point then the list is empty.

3. The CTC clicks on a button called 'Add Brother'.

4. A new dialog box opens with all the necessary fields required for
   adding a new person to the database. The CTC adds the information
   and clicks the save button.

5. The system takes the information entered and populates the Brother
   table in the database, making sure required fields were entered
   correctly, required fields, such as first and last name must be
   entered. If a required field is left blank or the data type is
   incorrect, the system displays an error message explain the problem
   and allow the CTC to correct the error.

6. The list of brothers reflects the addition made.

## CTC wants to add a congregation to the system
Actors: CTC
Steps:

1. CTC clicks on the 'Congregation' button at the main window.

2. A dialog box opens showing a list of every congregation already
   entered into the system along with the congregation's name. If
   nothing has been entered up to this point then the list is empty.

3. The CTC clicks on a button called 'Add Congregation'.

4. A new dialog box opens with all the necessary fields required for
   adding a new congregation to the database. The CTC adds the information
   and clicks the save button.

5. The system takes the information entered and populates the
   Congregation table in the database, making sure required fields
   were entered correctly, fields, such as the congregation's name or
   address must be entered. If a required field is left blank or the
   data type is incorrect, the system displays an error message
   explain the problem and allow the CTC to correct the error.

6. The list of congregation reflects the addition made.


## CTC  wishes to sort the list of brothers in various ways.
Actors: CTC
Context: The system knows the congregation the CTC belongs in.
Steps:

1. The CTC clicks on the button "Brothers" in the main window.

2. The CTC clicks on the button "List by" within the Brothers dialog.

3. The Brother List by dialog opens showing the CTC various ways the
   list of Brothers can be viewed.
   - By local Brothers
       - Sort the list of brothers by the local congregation of the
         CTC.
   - By congregation
       - Sort the list by the selected congregation.
   - By CTC
       - Sort the list by CTC of other congregations.

4. The CTC chooses the method he would like to view the list.

5. The list of brothers updates based on the selection made in step 4.
