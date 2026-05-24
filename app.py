from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

from config import Config

from extensions import db
from extensions import login_manager

app = Flask(__name__)
app.config.from_object(Config)
# app.config['SESSION_COOKIE_HTTPONLY'] = False

# # DATABASE

# db = SQLAlchemy(app)
db.init_app(app)

# # LOGIN MANAGER

# login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# IMPORTS MODELS

from models.user_model import User
from models.invoice_model import Invoice
from models.helpdesk_model import HelpdeskTicket, HelpdeskMessage

# USER LOADER

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# IMPORT ROUTES

from routes.auth_routes import *
from routes.invoice_routes import *
from routes.profile_routes import *
from routes.helpdesk_routes import *
from routes.admin_routes import *
from routes.seed_routes import *

# CREATE DB

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)