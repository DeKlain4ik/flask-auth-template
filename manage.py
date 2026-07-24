from app.settings import app
from app.database import DATABASE


with app.app_context():
    DATABASE.create_all()

if __name__ == '__main__':
    app.run(debug=True)