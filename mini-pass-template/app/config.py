import os
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'devkey')
    DB_HOST = os.environ.get('DATABASE_HOST', 'db')
    DB_USER = os.environ.get('DATABASE_USER', 'user')
    DB_PASSWORD = os.environ.get('DATABASE_PASSWORD', 'password')
    DB_NAME = os.environ.get('DATABASE_NAME', 'miniblog')
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER', '/app/uploads')
    S3_BUCKET = os.environ.get('S3_BUCKET', '')
    MAIL_HOST = os.environ.get('MAIL_HOST', 'mailhog')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 1025))
