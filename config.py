import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))

# Load .env file
load_dotenv(os.path.join(basedir, '.env'))


class Config:
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'

    # Server
    SERVER_NAME = os.environ.get('SERVER_NAME')

    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(basedir, 'app.db')
    ).replace('postgres://', 'postgresql://')

    # Logging
    LOG_TO_STDOUT = os.environ.get('LOG_TO_STDOUT')

    # Email Configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'True').lower() == 'true'
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')

    ADMINS = [
        os.environ.get('ADMIN_EMAIL', 'your-email@example.com')
    ]

    # Languages
    LANGUAGES = ['en', 'es']

    # Microsoft Translator
    MS_TRANSLATOR_KEY = os.environ.get('MS_TRANSLATOR_KEY')

    # Elasticsearch
    ELASTICSEARCH_URL = os.environ.get('ELASTICSEARCH_URL')

    # Redis
    REDIS_URL = os.environ.get(
        'REDIS_URL',
        'redis://'
    )

    # Pagination
    POSTS_PER_PAGE = 25
