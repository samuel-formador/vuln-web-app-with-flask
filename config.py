import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = 'SUPER_SECRET_KEY'

    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'database', 'app.db')

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # XSS - Permite roubar a cookie de sessao com XSS
    SESSION_COOKIE_HTTPONLY = False
