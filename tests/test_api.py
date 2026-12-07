import pytest
from app import app
from jobfeed.feed import is_fresher


@pytest.fixture
def client():
    return app.test_client()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_jobs(client):
    response = client.get("/jobs")

    assert response.status_code == 200
    assert response.is_json
    assert isinstance(response.json, list)
    assert len(response.json) > 0
    assert all(is_fresher(job) for job in response.json)


def test_city_filter(client):
    response = client.get("/jobs?city=Pune")

    assert response.status_code == 200
    assert len(response.json) > 0
    assert all(job["city"] == "Pune" for job in response.json)


def test_role_filter(client):
    response = client.get("/jobs?q=analyst")

    assert response.status_code == 200
    assert len(response.json) > 0
    assert all(
        "analyst" in job["title"].lower()
        for job in response.json
    )


def test_combined_filters(client):
    response = client.get("/jobs?city=Pune&q=analyst")

    assert response.status_code == 200
    assert len(response.json) > 0

    for job in response.json:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()


def test_no_results(client):
    response = client.get("/jobs?city=UnknownCity")

    assert response.status_code == 200
    assert response.json == []


def test_all_experience_levels(client):
    response = client.get("/jobs?fresher_only=false")

    assert response.status_code == 200
    assert any(not is_fresher(job) for job in response.json)


def test_invalid_fresher_parameter(client):
    response = client.get("/jobs?fresher_only=abc")

    assert response.status_code == 400
    assert "error" in response.json


def test_newest_first(client):
    response = client.get("/jobs")

    assert response.status_code == 200

    dates = [job["posted_on"] for job in response.json]
    assert dates == sorted(dates, reverse=True)