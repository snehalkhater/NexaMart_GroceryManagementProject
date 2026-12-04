
from datetime import datetime

from flask_login import UserMixin
from app import db, bcrypt


class User(UserMixin, db.Model):

    __tablename__ = "users"

    # Primary key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # User information
    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False,
        index=True
    )

    # Store hashed password, never plain text
    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    phone = db.Column(
        db.String(20),
        nullable=True
    )

    # customer or admin
    role = db.Column(
        db.String(20),
        nullable=False,
        default="customer"
    )

    # Account creation date
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Hash and save password
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

    # Verify password
    def check_password(self, password):
        return bcrypt.check_password_hash(
            self.password_hash,
            password
        )

    def __repr__(self):
        return f"<User {self.email}>"
