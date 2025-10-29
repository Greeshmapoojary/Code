import pytest
from server.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()


def test_hello_api(client):
    res = client.get('/api/hello')
    assert res.status_code == 200
    assert res.get_json() == {'message': 'Hello from Flask'}
