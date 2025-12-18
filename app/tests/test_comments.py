import json
import pytest
from app import create_app, db


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client


def test_add_comment(client):
    response = client.post(
        "/tasks/1/comments",
        data=json.dumps({"text": "Test comment"}),
        content_type="application/json"
    )

    assert response.status_code == 201
    assert response.get_json()["message"] == "Comment added"


def test_edit_comment(client):
    # First add a comment
    client.post(
        "/tasks/1/comments",
        data=json.dumps({"text": "Original comment"}),
        content_type="application/json"
    )

    # Edit the comment (id = 1)
    response = client.put(
        "/comments/1",
        data=json.dumps({"text": "Updated comment"}),
        content_type="application/json"
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Comment updated"


def test_delete_comment(client):
    # First add a comment
    client.post(
        "/tasks/1/comments",
        data=json.dumps({"text": "To be deleted"}),
        content_type="application/json"
    )

    # Delete the comment (id = 1)
    response = client.delete("/comments/1")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Comment deleted"
