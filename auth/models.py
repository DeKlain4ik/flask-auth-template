from app.database import DATABASE
import flask_login

class User(DATABASE.Model, flask_login.UserMixin):
    __tablename__ = 'user'

    id = DATABASE.Column(DATABASE.Integer, primary_key=True)
    email = DATABASE.Column(DATABASE.String, unique=True)
    password_hash = DATABASE.Column(DATABASE.String)
    