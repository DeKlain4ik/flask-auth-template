import flask


registration = flask.Blueprint('registration', 
                               __name__,
                                template_folder='templates', 
                                static_folder='static',
                                static_url_path='/auth/static'
                                )
login = flask.Blueprint('login', 
                               __name__,
                                template_folder='templates', 
                                static_folder='static',
                                static_url_path='/auth/static'
                                )