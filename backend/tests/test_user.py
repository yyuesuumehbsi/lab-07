import os

os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_NAME", "test")

from fastapi.testclient import TestClient  
from sqlalchemy import create_engine  
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool  
from user_backend.__main__ import app 
from user_backend.db import session as db_session  
from user_backend.models.base import Base  

test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
Base.metadata.create_all(test_engine)
db_session.engine = test_engine
db_session._session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)

client = TestClient(app)


def test_create_user():
    """Создание пользователя"""
    response = client.post(
        "/api/v1/users/",
        json={"name": "Ivan Ivanov", "age": 25, "male": True},
    )
    assert response.status_code == 201
    assert response.json() == 1


def test_get_existed_user():
    """Получение существующего пользователя"""
    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Ivan Ivanov",
        "age": 25,
        "male": True,
    }


def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_users():
    """Получение списка пользователей"""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "name": "Ivan Ivanov",
            "age": 25,
            "male": True,
        }
    ]


def test_update_user():
    """Обновление данных пользователя"""
    response = client.put(
        "/api/v1/users/1",
        json={"name": "Ivan Updated", "age": 26},
    )
    assert response.status_code == 204

    get_resp = client.get("/api/v1/users/1")
    assert get_resp.status_code == 200
    assert get_resp.json()["name"] == "Ivan Updated"
    assert get_resp.json()["age"] == 26


def test_delete_user():
    """Удаление пользователя"""
    response = client.delete("/api/v1/users", params={"user_id": 1})
    assert response.status_code == 204

    get_resp = client.get("/api/v1/users/1")
    assert get_resp.status_code == 404