from flask import Blueprint, render_template, request, redirect, session
import sqlite3, os

auth_bp = Blueprint("auth", __name__)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "shop.db")

def get_db():
    return sqlite3.connect(DB_PATH)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    msg = ""
    if request.method == "POST":
        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (request.form["user"], request.form["pass"])
        ).fetchone()

        if user:
            session["user"] = user[1]
            session["role"] = user[3]

            if user[3] == "admin":
                return redirect("/admin")
            else:
                return redirect("/")

        msg = "Sai tài khoản"

    return render_template("auth/login.html", msg=msg)


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")
