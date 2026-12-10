import os

def adres_bazy():
    adres = os.environ.get('DATABASE_URL', 'sqlite:///work_timer.db')
    if adres.startswith('postgres://'):
        adres= adres.replace('postgres://', 'postgresql://', 1)
    return adres

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', '')
    DEBUG = False
    WTF_I18N_ENABLED = False
    SQLALCHEMY_DATABASE_URI = adres_bazy()
    SQLALCHEMY_ECHO = False


class RozwojowaConfig(Config):
    DEBUG = True


class TestowaConfig(Config):
    TESTING = True
    SECRET_KEY = "testowy"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


KONFIGURACJE = {
    "rozwojowa": RozwojowaConfig,
    "produkcyjna": Config,
    "testowa": TestowaConfig,
}