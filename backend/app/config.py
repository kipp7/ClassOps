import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    @classmethod
    def init_app(cls, app):
        app.config.from_mapping(
            SECRET_KEY=os.getenv('SECRET_KEY', 'change-me-in-development'),
            SQLALCHEMY_DATABASE_URI=os.getenv(
                'DATABASE_URL',
                'sqlite:///classapp-dev.sqlite3'
            ),
            SQLALCHEMY_TRACK_MODIFICATIONS=False,
            UPLOAD_FOLDER=os.getenv(
                'UPLOAD_FOLDER',
                os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'uploads'))
            ),
            MAX_CONTENT_LENGTH=int(os.getenv('MAX_CONTENT_LENGTH', 100 * 1024 * 1024)),
            HOST=os.getenv('HOST', '0.0.0.0'),
            PORT=int(os.getenv('PORT', 5200)),
            FLASK_DEBUG=os.getenv('FLASK_DEBUG', 'false').lower() == 'true',
            PRINT_ROUTES=os.getenv('PRINT_ROUTES', 'false').lower() == 'true',
            AUTO_CREATE_TABLES=os.getenv('AUTO_CREATE_TABLES', 'false').lower() == 'true',
            CORS_ORIGINS=os.getenv('CORS_ORIGINS', '*'),
            MAIL_SERVER=os.getenv('MAIL_SERVER', 'smtp.qq.com'),
            MAIL_PORT=int(os.getenv('MAIL_PORT', 465)),
            MAIL_USE_SSL=os.getenv('MAIL_USE_SSL', 'true').lower() == 'true',
            MAIL_USERNAME=os.getenv('MAIL_USERNAME'),
            MAIL_PASSWORD=os.getenv('MAIL_PASSWORD'),
            MAIL_DEFAULT_SENDER=os.getenv('MAIL_DEFAULT_SENDER', os.getenv('MAIL_USERNAME')),
            FRONTEND_RESET_PASSWORD_URL=os.getenv(
                'FRONTEND_RESET_PASSWORD_URL',
                'http://localhost:1020/reset-password'
            ),
        )

    @classmethod
    def runtime(cls):
        return {
            'HOST': os.getenv('HOST', '0.0.0.0'),
            'PORT': int(os.getenv('PORT', 5200)),
            'FLASK_DEBUG': os.getenv('FLASK_DEBUG', 'false').lower() == 'true',
            'PRINT_ROUTES': os.getenv('PRINT_ROUTES', 'false').lower() == 'true',
        }
