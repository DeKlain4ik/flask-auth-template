import flask
from .settings import app
from auth.app import registration, login
from auth.views import registration_view, login_view
from main_page.app import main
from main_page.views import main_view


registration.add_url_rule('/registration', 
                          view_func=registration_view,
                          methods=['GET', 'POST']
                          )

login.add_url_rule('/login', 
                          view_func=login_view,
                          methods=['GET', 'POST']
                          )

main.add_url_rule("/",
                  view_func=main_view,
                  methods=['GET', 'POST'])

app.register_blueprint(registration)
app.register_blueprint(login)
app.register_blueprint(main)