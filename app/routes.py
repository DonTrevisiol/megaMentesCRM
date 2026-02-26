# app/routes.py

from flask import Blueprint, render_template, request, redirect, url_for, session
import sqlite3
from werkzeug.security import check_password_hash

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")
    
@main.route("/info")
def info():
	return """<h2>INFORMACION DEL MÉTODO BEBÉ POLÍGLOTA</h2><p>Aquí irá el contenido que muestran a los padres sobre el método...</p>"""


@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("megamentes.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session["user_id"] = user[0]
            session["rol"] = user[3]
            return redirect(url_for("main.dashboard"))

        return "Credenciales incorrectas"

    return render_template("login.html")


@main.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("main.login"))

    conn = sqlite3.connect("megamentes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM usuarios WHERE id = ?", (session["user_id"],))
    user = cursor.fetchone()
    conn.close()
    
    return render_template("dashboard.html", username=user[0])

@main.route("/logout")
def logout():
	session.clear()
	return redirect(url_for("main.login"))
