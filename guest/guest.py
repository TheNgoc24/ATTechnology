from flask import Blueprint, render_template, session, redirect
import sqlite3, os

guest_bp = Blueprint("guest", __name__)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "shop.db")

def get_db():
    return sqlite3.connect(DB_PATH)

@guest_bp.route("/")
def home():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()
    return render_template("guest/home.html", products=products)

@guest_bp.route("/cart")
def cart():
    return render_template("guest/cart.html", cart=session.get("cart", []))

@guest_bp.route("/add-to-cart/<int:id>")
def add_to_cart(id):
    db = get_db()
    product = db.execute(
        "SELECT * FROM products WHERE id=?", (id,)
    ).fetchone()

    cart = session.get("cart", [])
    cart.append(product)
    session["cart"] = cart

    return redirect("/cart")

@guest_bp.route("/success")
def success():
    session.pop("cart", None)
    return render_template("guest/success.html")
