import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Home route
@app.route("/")
def home():
    return render_template("index.html")

# Admin login page
@app.route("/admin")
def admin_login():
    return render_template("adminlogin.html")

# Admin login form action
@app.route("/adminloginAction", methods=["POST"])
def adminlogin_action():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "admin123":
        session["admin"] = username
        flash("Login successful!", "success")
        return redirect(url_for("admin_dashboard"))
    else:
        flash("Invalid credentials", "danger")
        return redirect(url_for("admin_login"))

# Admin dashboard
@app.route("/admin/dashboard")
def admin_dashboard():
    if "admin" not in session:
        return redirect(url_for("admin_login"))
    return "Welcome to Admin Dashboard!"

# Logout
@app.route("/logout")
def logout():
    session.pop("admin", None)
    flash("Logged out", "info")
    return redirect(url_for("home"))

@app.route("/admin/users/add", methods=["POST"])
def add_user():
    name = request.form.get("name")
    email = request.form.get("email")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
    except sqlite3.IntegrityError:
        flash("Email already exists!", "danger")
    conn.close()
    return redirect(url_for("manage_users"))

if __name__ == "__main__":
    app.run(debug=True)
