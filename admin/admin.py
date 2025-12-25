from flask import Blueprint, render_template, request, redirect, session, url_for
import sqlite3, os
from functools import wraps

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "shop.db")

def get_db():
    return sqlite3.connect(DB_PATH)

# ===== DECORATOR PHÂN QUYỀN ADMIN =====
def admin_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("auth.login"))

        if session.get("role") != "admin":
            return "Bạn không có quyền truy cập", 403

        return f(*args, **kwargs)
    return wrap

# ===== DASHBOARD (CHỈ GET) =====
@admin_bp.route("/", methods=["GET"])
@admin_required
def dashboard():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()
    return render_template("admin/dashboard.html", products=products)

# ===== ADD PRODUCT =====
@admin_bp.route("/add", methods=["GET", "POST"])
@admin_required
def add():
    if request.method == "POST":
        with get_db() as db:
            db.execute(
                "INSERT INTO products(name, price) VALUES (?, ?)",
                (request.form["name"], request.form["price"])
            )
        return redirect(url_for("admin.dashboard"))

    return render_template("admin/admin_add.html")

# ===== DELETE PRODUCT =====
@admin_bp.route("/delete/<int:id>", methods=["GET"])
@admin_required
def delete(id):
    with get_db() as db:
        db.execute("DELETE FROM products WHERE id=?", (id,))
    return redirect(url_for("admin.dashboard"))
