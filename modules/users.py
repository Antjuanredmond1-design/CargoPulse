from app import db
from flask_login import UserMixin
from flask_bcrypt import generate_password_hash, check_password_hash

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(50), nullable=False)  # "carrier", "broker", "admin"

    mc_number = db.Column(db.String(50), nullable=True)
    dot_number = db.Column(db.String(50), nullable=True)
    bond = db.Column(db.String(50), nullable=True)
    company_name = db.Column(db.String(120), nullable=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_carrier(self):
        return self.role.lower() == "carrier"

    def is_broker(self):
        return self.role.lower() == "broker"

    def is_admin(self):
        return self.role.lower() == "admin"