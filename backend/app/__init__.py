from flask import Flask, jsonify
import click
from flask_cors import CORS
from app.models import db
from flask_mail import Mail
from app.config import Config

mail = Mail()

def create_app():
    app = Flask(__name__)
    Config.init_app(app)
    CORS(app, origins=app.config['CORS_ORIGINS'])

    db.init_app(app)
    mail.init_app(app)

    from app.routes.auth import auth_bp
    from app.routes.notices import notices_bp
    from app.routes.upload import upload_bp
    from app.routes.activities import activities_bp
    from app.routes.courses import courses_bp
    from app.routes.enrollments import enrollments_bp
    from app.routes.attendance import attendance_bp

    app.register_blueprint(auth_bp, url_prefix='/classapi')
    app.register_blueprint(notices_bp, url_prefix='/classapi')
    app.register_blueprint(upload_bp, url_prefix='/classapi')
    app.register_blueprint(activities_bp, url_prefix='/classapi')
    app.register_blueprint(courses_bp, url_prefix='/classapi')
    app.register_blueprint(enrollments_bp, url_prefix='/classapi')
    app.register_blueprint(attendance_bp, url_prefix='/classapi')

    @app.get('/health')
    def health_check():
        return jsonify({'service': 'classops', 'status': 'ok'})

    @app.cli.command('init-db')
    def init_db_command():
        db.create_all()
        click.echo('Initialized the database.')

    if app.config['AUTO_CREATE_TABLES']:
        with app.app_context():
            db.create_all()

    return app
