import flask
from .app import registration
import flask_login
from app.database import DATABASE
from .models import User
import werkzeug.security as security



def registration_view():

    if flask_login.current_user.is_authenticated:
        return flask.redirect("/")

    if flask.request.method == "POST":
        email = flask.request.form.get('email')
        password = flask.request.form.get('password')

        if not (password and email):
            flask.flash("Check that the fields are filled in correctly!", "error")
            return flask.render_template('registration.html')

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flask.flash("The user with such an email is already registered!", "error")
            return flask.render_template("registration.html")

        hashed_password = security.generate_password_hash(password)

        user = User(email=email, password_hash=hashed_password)
        DATABASE.session.add(user)
        DATABASE.session.commit()

        flask_login.login_user(user)

        return flask.redirect("/")
    
    return flask.render_template('registration.html')

def login_view():

    if flask_login.current_user.is_authenticated:
        return flask.redirect("/")

    if flask.request.method == 'POST':
        email = flask.request.form.get("email")
        password = flask.request.form.get("password")

        filtered_user = User.query.filter_by(email=email).first()

        if filtered_user and security.check_password_hash(filtered_user.password_hash, password):
            flask_login.login_user(filtered_user)
            return flask.redirect("/")
        
        flask.flash("Invalid email or password!", "error")
        return flask.render_template('login.html')

    return flask.render_template('login.html')