import pytest
from unittest.mock import patch
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"

def test_generate_no_ingredients(client):
    res = client.post("/api/recipes/generate", json={})
    assert res.status_code == 400

def test_generate_empty_list(client):
    res = client.post("/api/recipes/generate", json={"ingredients": []})
    assert res.status_code == 400

@patch("app.routes.generate_recipes")
def test_generate_returns_recipes(mock_gen, client):
    mock_gen.return_value = [{"name": "Test Recipe", "steps": []}]
    res = client.post("/api/recipes/generate",
                      json={"ingredients": ["chicken", "rice"]})
    assert res.status_code == 200
    assert "recipes" in res.get_json()

@patch("app.routes.generate_recipes")
def test_generate_with_pantry(mock_gen, client):
    mock_gen.return_value = [{"name": "Pantry Recipe"}]
    res = client.post("/api/recipes/generate",
                      json={"ingredients": ["eggs"], "pantry": ["flour", "butter"]})
    assert res.status_code == 200

def test_get_pantry(client):
    res = client.get("/api/pantry")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)

def test_add_pantry_item(client):
    res = client.post("/api/pantry", json={"name": "olive oil"})
    assert res.status_code == 201

def test_save_recipe(client):
    res = client.post("/api/recipes/save",
                      json={"name": "Pasta", "steps": ["boil water"]})
    assert res.status_code == 201

def test_get_saved_recipes(client):
    res = client.get("/api/recipes/saved")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)

def test_health_returns_json(client):
    res = client.get("/health")
    assert res.content_type == "application/json"

def test_generate_with_multiple_ingredients(mock_gen=None):
    pass  # placeholder — expand as you build more features

def test_generate_missing_key(client):
    res = client.post("/api/recipes/generate", json={"pantry": ["salt"]})
    assert res.status_code == 400