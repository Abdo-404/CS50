# YOUR PROJECT TITLE : Users Trips
#### Video Demo:  <https://youtu.be/fmNo2rL9wkE>
#### Description:
“Users Trips” is a website that can manage and organize trips for local tourism companies
especially for those who need to handle their travels and need a booking system
The system handles registration for the users and keeps track of each user with their trips and each trip with their users
The system includes information about the buses and the admins
This website has a dashboard page where you can manage and control all trips and edit the entire system

you are welcome to visit it
https://abdoalsayed.pythonanywhere.com/

for good understanding of how this project works we need to go through all the files
let's start by the python code (app.py)

after importing all liabilities needed
We have to run Flask and import the database

a SQLite database contains three tables one for users, one for trips, and one for assigning every user to their trip

TABLE users (id, name, password, email, number, location, nationality, identity, emergency, supervisor);
TABLE trips (id, sup_id, num_bus, color, time, time_back, price, capacity, place, details, reserve);
TABLE users_trips (id_trip, id_user, seats);

The home function is called by route (/)
render index.html as home page to display a table with trips ordered by their time and filtered to allow only incoming and incomplete trips, with a button for each trip, redirect to the booking route
The booking button will render the login route if the user hasn't logged in

All pages have a layout in layout.html with the navigation bar and include the css and javascript file

login function with route /login render login.html
has two inputs to make the user enter their email and password, and checks them if they are correct with a hyperlink redirect to the forget function
If they are correct, redirect to the homepage, and if they are not, render the error.html page that displays email or password is incorrect

The forget function, with /forget root, will run forget.html, which displays a form with a single input to enter the user's email that receives the password of the users via the submit button, and if the email is not registered, it show error message page that displays an incorrect email

The register function called by /register root and render register.html, which displays an input form to make the user enter their information, and it'll make sure that the information is entered correctly and has no email redundancy, to add the new user to the database

The logout function with root /logout will clear the session and redirect the homepage

The edit function will allow the user to edit their information by rendering edit.html with root /edit if the user is registered then it will redirect to login page

The my_trips function with root /my_trips will render my_trips.html if the user is registered to display a table with booked trips from the user ordered by their time and filtered to allow only incoming and incomplete trips, with a edit button for each trip

The book function with root /book will render book.html to display confirmation page that shows the details about the trip and the user and selecting the number of seats then redirect to my_trips page
this page has only POST method

The booked function with root /booked to add the booking to the database by assigning the user to the trip 
this page has only POST method

if you click edit from my_trip page, it will show the edit form and also the delete button that runs The del_my_trip function with root /del_my_trip will delete the trip by updating the database
this page has only POST method

The dashboard function with root /dashboard. you can call it via the navigation bar if the user is a supervisor. it will render dashboard.html to display two tables one for trips ordered by their time and another for users both of them have a view button to show the associated trips or users for each one. The trips table has an edit button to call the edit_trip function. The table of users has a button to call the supervisor function

The add_trip function with root /add_trip. you can call it via the navigation bar if the user is a supervisor. will render add_trip.html to display a form to add the new trip to the database

The edit_trip function with root /edit_trip. you can call it via dashboard page will render edit_trip.html that display a form to update the trip in the database by calling edited_trip
this page has only POST method

The users function with root /users will render users.html to display The trips associated with this user
this page has only POST method

The trips function with root /trips will render trips.html to display The users associated with this trip
this page has only POST method

if you click edit_trip from dashboard page, it will show the edit form and also the delete button that runs The delete function with root /delete will delete the trip by updating the database
this page has only POST method

if you click add or remove from users table of dashboard page it will change the user's state from normal to supervisor and vice versa by running supervisor function with root /supervisor by updating the database