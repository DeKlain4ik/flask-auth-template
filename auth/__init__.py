from .app import *
from .views import *
from .models import *

from app.settings import login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))