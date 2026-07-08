from app.models import User, db


def test_app_registers_expected_routes(app):
    routes = {rule.rule for rule in app.url_map.iter_rules()}

    assert "/health" in routes
    assert "/classapi/login" in routes
    assert "/classapi/register" in routes
    assert "/classapi/notices" in routes
    assert "/classapi/activities" in routes
    assert "/classapi/courses" in routes
    assert "/classapi/upload" in routes


def test_register_hashes_password_and_login_returns_token(client, app):
    response = client.post(
        "/classapi/register",
        json={
            "username": "student1",
            "password": "correct-horse-battery-staple",
            "name": "Student One",
            "email": "student1@example.com",
        },
    )

    assert response.status_code == 200
    assert response.get_json()["status"] == "success"

    with app.app_context():
        user = User.query.filter_by(username="student1").first()
        assert user is not None
        assert user.password != "correct-horse-battery-staple"
        assert user.password.startswith(("scrypt:", "pbkdf2:"))

    login_response = client.post(
        "/classapi/login",
        json={
            "username": "student1",
            "password": "correct-horse-battery-staple",
        },
    )

    payload = login_response.get_json()
    assert login_response.status_code == 200
    assert payload["status"] == "success"
    assert payload["role"] == "student"
    assert payload["token"]


def test_legacy_plaintext_password_is_upgraded_on_login(client, app):
    with app.app_context():
        user = User(
            username="legacy",
            password="plaintext-password",
            name="Legacy User",
            email="legacy@example.com",
        )
        db.session.add(user)
        db.session.commit()

    response = client.post(
        "/classapi/login",
        json={"username": "legacy", "password": "plaintext-password"},
    )

    assert response.status_code == 200

    with app.app_context():
        user = User.query.filter_by(username="legacy").first()
        assert user.password != "plaintext-password"
        assert user.password.startswith(("scrypt:", "pbkdf2:"))


def test_notices_endpoint_starts_empty(client):
    response = client.get("/classapi/notices")

    assert response.status_code == 200
    assert response.get_json() == []


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"service": "classops", "status": "ok"}


def test_init_db_cli(app):
    runner = app.test_cli_runner()

    result = runner.invoke(args=["init-db"])

    assert result.exit_code == 0
    assert "Initialized the database." in result.output
