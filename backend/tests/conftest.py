import os

import pytest

from app import create_app
from app.models import db


@pytest.fixture()
def app(monkeypatch):
    monkeypatch.setenv("SECRET_KEY", "test-secret-key")
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    monkeypatch.setenv("UPLOAD_FOLDER", os.path.abspath("test-uploads"))
    monkeypatch.setenv("MAIL_USERNAME", "test@example.com")
    monkeypatch.setenv("MAIL_PASSWORD", "test-mail-password")
    monkeypatch.setenv("MAIL_DEFAULT_SENDER", "test@example.com")
    monkeypatch.setenv("CORS_ORIGINS", "*")

    flask_app = create_app()
    flask_app.config.update(TESTING=True)

    with flask_app.app_context():
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
