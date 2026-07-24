import flask
import flask_login

def main_view():
    if not flask_login.current_user.is_authenticated:
        return flask.redirect("/login")
    
    return flask.render_template("main.html")