import asyncio

import pytest
from fastapi import HTTPException
from jose import jwt

from service import auth_service, user_service


def test_password_is_hashed_and_verified():
    hashed = user_service.get_password_hash("my-password")
    assert hashed != "my-password"
    assert user_service.verify_password("my-password", hashed)
    assert not user_service.verify_password("wrong-password", hashed)


def test_valid_token_returns_the_right_user(monkeypatch):
    async def fake_get_user(user_id):
        return user_id

    monkeypatch.setattr(user_service, "get_user_by_id", fake_get_user)
    token = auth_service.create_access_token("gal", 7).jwt_token
    assert asyncio.run(auth_service.validate_user(token)) == 7


def test_token_signed_with_another_key_is_rejected():
    fake_token = jwt.encode({"subject": "gal", "id": 7}, "wrong-key", "HS256")
    with pytest.raises(HTTPException):
        asyncio.run(auth_service.validate_user(fake_token))
