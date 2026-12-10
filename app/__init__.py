from flask import Flask


from .config import KONFIGURACJE
from .extensions import db, login_manager, migrate, csrf

def create_app(nazwa_konfiguracji="rozwojowa"):
    app = Flask(__name__)
    app.json.ensure_ascii = False
    app.config.from_object(KONFIGURACJE[nazwa_konfiguracji])
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)
    csrf.init_app(app)

    return app