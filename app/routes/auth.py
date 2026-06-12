from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for
)
from flask_login import (
    login_user,
    logout_user,
    login_required
)

from app.models import db
from app.models.user import User

auth_bp = Blueprint(
    "auth",
    __name__
)

from app.security.extensions import bcrypt


@auth_bp.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]

        email = request.form["email"]

        password = request.form["password"]

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        user = User(
            fullname=fullname,
            email=email,
            password_hash=password_hash
        )

        db.session.add(user)
        db.session.commit()

        return redirect("/register")

    return render_template(
        "register.html"
    )
    
@auth_bp.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email
        ).first()

        if user and bcrypt.check_password_hash(
            user.password_hash,
            password
        ):

            login_user(user)

            return redirect("/dashboard")

        return "Email atau password salah"

    return render_template(
        "login.html"
    )

@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect("/login")