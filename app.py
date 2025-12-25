from flask import Flask
from admin.admin import admin_bp
from auth.auth import auth_bp
from guest.guest import guest_bp
import os

app = Flask(__name__)
app.secret_key = "secret123"

app.register_blueprint(admin_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(guest_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))