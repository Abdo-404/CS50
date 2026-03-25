from cs50 import SQL
from flask import Flask, render_template, request, redirect, session
from flask_session import Session
from datetime import datetime, timedelta
from email.message import EmailMessage
import smtplib
import ssl

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///database.db")

@app.route("/")
def home():
    row_trips = db.execute("SELECT * FROM trips WHERE datetime(time) > datetime('now', 'localtime') and reserve < capacity ORDER BY time")
    logedin=""
    if "id" in session:
        logedin="user"
        
        if db.execute("SELECT * FROM users WHERE supervisor = TRUE and id = ?", session["id"]):
            logedin="supervisor"
        
        return render_template("index.html", row_trips=row_trips, logedin=logedin)
    
    return render_template("index.html", row_trips=row_trips, logedin=logedin)



@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        rows = db.execute("SELECT password, id FROM users WHERE email = ?", email)

        if rows and (rows[0]["password"] == password):
            session["id"] = rows[0]["id"]
            return redirect("/")
        else:
            return render_template("error.html",error="Incorrect email or password", logedin="")
    
    return render_template("login.html", logedin="")

@app.route("/register", methods=["GET", "POST"])
def register():
    session.clear()
    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")
        email = request.form.get("email")
        number = request.form.get("number")
        location = request.form.get("location")
        nationality = request.form.get("nationality")
        identity = request.form.get("identity")
        emergency = request.form.get("emergency")
        
        rows = db.execute("SELECT * FROM users WHERE email = ?", email)

        if len(rows) > 0:
            return render_template("error.html",error="Email already exists")
        
        try:
            db.execute("INSERT INTO users (name, password, email, number, location, nationality, identity, emergency) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
                                        ,name, password, email, number, location, nationality, identity, emergency)
            return redirect("/login")
        except:
            return render_template("error.html",error="unable to complete your request", logedin="")

    return render_template("register.html",logedin="")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/forgot", methods=["GET", "POST"])
def forgot():
    session.clear()
    if request.method == "POST":
        email = request.form.get("email")
        rows = db.execute("SELECT password FROM users WHERE email = ?", email)
        if rows:
            context = ssl.create_default_context()
            msg = EmailMessage()
            msg["Subject"] = "YOUR Password"
            msg["From"] = "abdo.zero.27@gmail.com" ###################################################################################################
            msg["To"] = email
            msg.set_content(rows[0]['password'])
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls(context=context)
                server.login("abdo.zero.27@gmail.com","eecdcfyynxmiuene")##############################################################################
                server.send_message(msg)
            return render_template("message.html",message="The password has been sent to the email", logedin="")
        else:
            return render_template("error.html",error="Incorrect email", logedin="")
    
    return render_template("forgot.html", logedin="")



@app.route("/edit", methods=["GET", "POST"])
def edit():
    if "id" in session:
        
        if request.method == "POST":
            
            name = request.form.get("name")
            password = request.form.get("password")
            email = request.form.get("email")
            number = request.form.get("number")
            location = request.form.get("location")
            nationality = request.form.get("nationality")
            identity = request.form.get("identity")
            emergency = request.form.get("emergency")
            
            rows = db.execute("SELECT id FROM users WHERE email = ?", email)

            if len(rows) == 0 or (len(rows) == 1 and session["id"] == rows[0]["id"]):
                try:
                    db.execute("UPDATE users SET name = ?, password = ?, email = ?, number = ?, location = ?, nationality = ?, identity = ?, emergency = ? WHERE id = ?",
                                name, password, email, number, location, nationality, identity, emergency, session["id"])
                    return redirect("/login")
                except:
                    return render_template("error.html",error="unable to complete your request", logedin="")
            else:
                return render_template("error.html",error="Email already exists")
        
        rows = db.execute("SELECT * FROM users WHERE id = ?", session["id"]) 
        return render_template("edit.html", rows=rows, logedin="user")
    
    return redirect("/login")

@app.route("/my_trips")
def my_trips():
    if "id" in session:
        logedin="user"
        
        if db.execute("SELECT * FROM users WHERE supervisor = TRUE and id = ?", session["id"]):
            logedin="supervisor"

        row_trips = db.execute("""SELECT users.name, users.number, trips.*, users_trips.seats FROM trips
                               LEFT JOIN users_trips ON trips.id = users_trips.id_trip 
                               LEFT JOIN users ON trips.sup_id = users.id WHERE datetime(time) > datetime('now', 'localtime') 
                               AND users_trips.id_user = ? ORDER BY time""", session["id"])
        
        return render_template("my_trips.html", row_trips=row_trips, logedin=logedin)
    
    return redirect("/")

@app.route("/book", methods=["POST"])
def book():
    if "id" in session:
        logedin="user"

        trip_id = request.form.get("trip_id")

        row_trips = db.execute("SELECT * FROM trips WHERE id = ?", trip_id)
        row_users = db.execute("SELECT * FROM users WHERE id = ?", session["id"])

        if row_users[0]["supervisor"] == True:
            logedin="supervisor"
        
        rows_users_trips = db.execute("SELECT seats FROM users_trips WHERE id_trip = ? and id_user = ?", trip_id, session["id"])
        state = ""
        seats = 1
        if rows_users_trips:
            state = "edit"
            seats = rows_users_trips[0]["seats"]
        
        return render_template("book.html", row_users=row_users, row_trips=row_trips, logedin=logedin, state=state, seats=seats)
    
    return redirect("/login")

@app.route("/booked", methods=["POST"])
def booked():
    if "id" in session:

        name = request.form.get("name")
        number = request.form.get("number")
        location = request.form.get("location")
        emergency = request.form.get("emergency")
        seats = request.form.get("seats")
        trip_id = request.form.get("trip_id")

        old_seats = 0
        rows_users_trips = db.execute("SELECT seats FROM users_trips WHERE id_trip = ? and id_user = ?", trip_id, session["id"])
        if rows_users_trips:
            old_seats = int(rows_users_trips[0]["seats"])

        rows_trips = db.execute("SELECT * FROM trips WHERE id = ?", trip_id)
        
        capacity = int(rows_trips[0]["capacity"])
        reserve = int(rows_trips[0]["reserve"]) + int(seats) - old_seats

        if reserve <= capacity:
            try:
                db.execute("UPDATE users SET name = ?, number = ?, location = ?, emergency = ? WHERE id = ?",
                            name, number, location, emergency, session["id"])
                
                if rows_users_trips:
                    db.execute("UPDATE trips SET reserve = reserve - (SELECT seats FROM users_trips WHERE id_trip = ? and id_user = ?) WHERE id = ?", trip_id, session["id"], trip_id)
                    db.execute("DELETE FROM users_trips WHERE id_trip = ? and id_user = ?", trip_id, session["id"])

                db.execute("UPDATE trips SET reserve = reserve + ? WHERE id = ?", seats, trip_id)

                db.execute("INSERT INTO users_trips (id_trip, id_user, seats) VALUES (?, ?, ?)", trip_id, session["id"], seats)
                
                if request.form.get('check'):
                    db.execute("UPDATE trips SET sup_id = ? WHERE id = ?", session["id"], trip_id)

                return redirect("/my_trips")
            except:
                return render_template("error.html",error="unable to complete your request", logedin="")
        
        return render_template("error.html",error="There are no enough seats available", logedin="")

    return redirect("/")

@app.route("/del_my_trip", methods=["POST"])
def del_my_trip():
    if "id" in session:

        trip_id = request.form.get("trip_id")
        rows = db.execute("SELECT time, sup_id FROM trips WHERE id = ?", trip_id)
        time = datetime.strptime(rows[0]["time"], "%Y-%m-%d %H:%M:%S")
        time -= timedelta(hours = 6)

        if time > datetime.now() or db.execute("SELECT * FROM users WHERE supervisor = TRUE and id = ?", session["id"]):
            try:
                db.execute("UPDATE trips SET reserve = reserve - (SELECT seats FROM users_trips WHERE id_trip = ? and id_user = ?) WHERE id = ?", trip_id, session["id"], trip_id)

                db.execute("DELETE FROM users_trips WHERE id_trip = ? and id_user = ?", trip_id, session["id"])

                if rows[0]["sup_id"] == session["id"]:
                    db.execute("UPDATE trips SET sup_id = NULL WHERE id = ?", trip_id)

                return redirect("/my_trips")
            except:
                return render_template("error.html",error="unable to complete your request", logedin="")
            
        return render_template("error.html",error="Unable to delete this trip due to the booking policy. ", logedin="")
        
    return redirect("/")



@app.route("/dashboard")
def dashboard():
    
    rows = db.execute("SELECT * FROM users WHERE supervisor = TRUE and id = ?", session["id"])

    if "id" in session and rows:
        row_users = db.execute("SELECT * FROM users")
        row_trips = db.execute("SELECT * FROM trips ORDER BY time")
        return render_template("dashboard.html", row_users=row_users, row_trips=row_trips, logedin="supervisor")

    return redirect("/")

@app.route("/add_trip", methods=["GET", "POST"])
def add_trip():
    if request.method == "POST":
        sup_id = request.form.get("sup_id")
        num_bus = request.form.get("num_bus")
        color = request.form.get("color")
        time = request.form.get("time")
        time_back = request.form.get("time_back")
        price = request.form.get("price")
        capacity = request.form.get("capacity")
        place = request.form.get("place")
        details = request.form.get("details")

        try:
            db.execute("INSERT INTO trips (sup_id, num_bus, color, time, time_back, price, capacity, place, details) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)"
                                        ,sup_id, num_bus, color, time, time_back, price, capacity, place, details)
            return redirect("/dashboard")
        except:
            return render_template("error.html",error="unable to complete your request", logedin="")
    
    if "id" in session and db.execute("SELECT * FROM users WHERE supervisor = TRUE and id = ?", session["id"]):
        rows = db.execute("SELECT * FROM users WHERE supervisor = ?", True)
        return render_template("add_trip.html",rows=rows,logedin="supervisor")

    return redirect("/")

@app.route("/edit_trip", methods=["POST"])
def edit_trip():
    trip_id = request.form.get("trip_id")

    rows_trips = db.execute("SELECT * FROM trips WHERE id = ?", trip_id)
    rows_users = db.execute("SELECT * FROM users WHERE supervisor = ?", True)
    sup_id = rows_trips[0]["sup_id"]
    if sup_id:
        sup_name = db.execute("SELECT name FROM users WHERE id = ?", rows_trips[0]["sup_id"])
        sup_name = sup_name[0]["name"]
    else:
        sup_name = "Supervisor"
    return render_template("edit_trip.html", rows_trips=rows_trips, rows_users=rows_users, sup_name=sup_name, sup_id=sup_id, logedin="supervisor")

@app.route("/edited_trip", methods=["POST"])
def edited_trip():
    sup_id = request.form.get("sup_id")
    num_bus = request.form.get("num_bus")
    color = request.form.get("color")
    time = request.form.get("time")
    time_back = request.form.get("time_back")
    price = request.form.get("price")
    capacity = request.form.get("capacity")
    place = request.form.get("place")
    details = request.form.get("details")
    id = request.form.get("id")

    if sup_id == "None":
        sup_id = None

    try:
        db.execute("UPDATE trips SET sup_id = ?, num_bus = ?, color = ?, time = ?, time_back =?, price = ?, capacity = ?, place = ?, details = ? WHERE id = ?",
                    sup_id, num_bus, color, time, time_back, price, capacity, place, details, id)
        return redirect("/dashboard")
    except:
        return render_template("error.html",error=sup_id, logedin="")

@app.route("/delete_trip", methods=["POST"])
def delete_trip():

    trip_id = request.form.get("trip_id")

    row_users = db.execute("SELECT * FROM users_trips WHERE id_trip = ?", trip_id)

    if not row_users:
        try:
            db.execute("DELETE FROM trips WHERE id = ?", trip_id)
            return redirect("/dashboard")
        except:
            return render_template("error.html",error="unable to complete your request", logedin="")
        
    return render_template("error.html",error="Can't delete a trip that has users", logedin="")

@app.route("/users", methods=["POST"])
def users():
    
    trip_id = request.form.get("trip_id")
    row_users = db.execute("SELECT * FROM users WHERE id IN (SELECT id_user FROM users_trips WHERE id_trip = ?)", trip_id)
    return render_template("users.html", row_users=row_users, trip_id=trip_id, logedin="supervisor")

@app.route("/trips", methods=["POST"])
def trips():
    
    user_id = request.form.get("user_id")
    row_trips = db.execute("SELECT * FROM trips WHERE id IN (SELECT id_trip FROM users_trips WHERE id_user = ?) ORDER BY time", user_id)
    return render_template("trips.html", row_trips=row_trips, user_id=user_id, logedin="supervisor")

@app.route("/delete", methods=["POST"])
def delete():

    trip_id = request.form.get("trip_id")
    user_id = request.form.get("user_id")

    try:
        db.execute("UPDATE trips SET reserve = reserve - (SELECT seats FROM users_trips WHERE id_trip = ? and id_user = ?) WHERE id = ?", trip_id, user_id, trip_id)
        db.execute("DELETE FROM users_trips WHERE id_trip = ? and id_user = ?", trip_id, user_id)
        return redirect("/dashboard")
    except:
        return render_template("error.html",error="unable to complete your request", logedin="")

@app.route("/supervisor", methods=["POST"])
def supervisor():

    user_id = request.form.get("user_id")
    
    if request.form.get("supervisor") == "1":
        supervisor = False
    else:
        supervisor = True            

    try:
        db.execute("UPDATE users SET supervisor = ? WHERE id = ?", supervisor, user_id)
        return redirect("/dashboard")
    except:
        return render_template("error.html",error="unable to complete your request", logedin="")



if __name__ == "__main__":
    app.run(debug=True)