import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'poetry-foundation-mock-secret-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', f'sqlite:///{os.path.join(BASE_DIR, "poetry.db")}'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    POEMS_PER_PAGE = 20
    POETS_PER_PAGE = 20
    ARTICLES_PER_PAGE = 20
    SEARCH_PER_PAGE = 20
