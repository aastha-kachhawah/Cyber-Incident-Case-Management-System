import os
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "cybersecret"


# DATABASE CONNECTION
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# HOME PAGE (LOGIN PAGE)
@app.route("/")
def home():
    return render_template("login.html")


# LOGIN FUNCTION
@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    db = get_db()

    user = db.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    ).fetchone()

    if user:
        session["user"] = username
        return redirect("/dashboard")
    else:
        return "Invalid username or password"


# DASHBOARD PAGE
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    db = get_db()

    incidents = db.execute("SELECT * FROM incidents").fetchall()

    return render_template("dashboard.html", incidents=incidents)


# REPORT INCIDENT PAGE
@app.route("/report")
def report():

    if "user" not in session:
        return redirect("/")

    return render_template("report_incident.html")


# SUBMIT INCIDENT + FILE UPLOAD
@app.route("/submit_incident", methods=["POST"])
def submit_incident():

    title = request.form["title"]
    description = request.form["description"]
    severity = request.form["severity"]

    file = request.files["evidence"]

    if file and file.filename != "":
        filepath = os.path.join("static", file.filename)
        file.save(filepath)

    db = get_db()

    db.execute(
        "INSERT INTO incidents (title, description, severity, status) VALUES (?,?,?,?)",
        (title, description, severity, "Open")
    )

    db.commit()

    return redirect("/dashboard")


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# RUN APP
if __name__ == "__main__":
    app.run(debug=True)