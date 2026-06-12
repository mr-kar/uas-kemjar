from flask import Flask
from dotenv import load_dotenv
from app.models import db
from app.models.user import User
from app.routes.auth import auth_bp
from app.security.extensions import bcrypt
from flask_login import LoginManager
from flask_login import (
    login_required,
    current_user
)

import os

load_dotenv()

app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)
login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "auth.login"
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(
        int(user_id)
    )
bcrypt.init_app(app)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+pymysql://"
    f"{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
app.register_blueprint(auth_bp)

with app.app_context():
    try:
        db.engine.connect()
        print("DATABASE CONNECTED")
    except Exception as e:
        print("DATABASE ERROR")
        print(e)

@app.route("/")
def home():
    return "Smart Waste Report Running"

@app.route("/dashboard")
@login_required
def dashboard():

    return f"""
    Selamat datang
    {current_user.fullname}
    """

if __name__ == "__main__":
    app.run(debug=True)