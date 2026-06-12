from . import db
from flask_login import UserMixin


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    fullname = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100),
                      unique=True,
                      nullable=False)

    password_hash = db.Column(db.String(255),
                              nullable=False)

    role = db.Column(db.String(20),
                     default="user")

    is_active = db.Column(db.Boolean,
                          default=True)