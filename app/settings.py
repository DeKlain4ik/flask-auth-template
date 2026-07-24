import flask
import os
import flask_login
from dotenv import load_dotenv

load_dotenv()

app = flask.Flask(__name__,
                  instance_path = os.path.abspath(os.path.join(__file__, '..', 'instance'))
                  )

app.secret_key = os.environ.get("SECRET_KEY")
if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not set. Check your .env file.")

login_manager = flask_login.LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login_view'

