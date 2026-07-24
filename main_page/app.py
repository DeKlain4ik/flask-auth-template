import flask


main = flask.Blueprint('main', 
                        __name__,
                        template_folder='templates', 
                        static_folder='static',
                        static_url_path='/main_page/static'
                        )