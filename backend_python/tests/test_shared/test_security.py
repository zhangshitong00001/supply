# =============================================================================
# Chuanliang Supply Chain System — Security Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from app.shared.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
    generate_jti,
)
from app.config import settings


class TestPasswordHashing:
    """Tests for bcrypt password hashing and verification."""

    def test_hash_password_returns_string(self):
        result = hash_password("test_password123")
        assert isinstance(result, str)
        assert result.startswith("$2b$") or result.startswith("$2a$")

    def test_hash_password_different_each_time(self):
        h1 = hash_password("same_password")
        h2 = hash_password("same_password")
        assert h1 != h2  # bcrypt salts are unique

    def test_verify_correct_password(self):
        hashed = hash_password("mysecret123")
        assert verify_password("mysecret123", hashed) is True

    def test_verify_incorrect_password(self):
        hashed = hash_password("mysecret123")
        assert verify_password("wrong_password", hashed) is False

    def test_verify_password_with_invalid_hash(self):
        assert verify_password("anything", "not_a_valid_hash") is False

    def test_hash_long_password_truncates_to_72_bytes(self):
        """bcrypt truncates to 72 bytes; verify this works correctly."""
        long_pwd = "a" * 100
        hashed = hash_password(long_pwd)
        assert verify_password(long_pwd, hashed) is True


class TestJWT:
    """Tests for JWT token creation and validation."""

    def test_create_access_token(self):
        jti = generate_jti()
        token = create_access_token(
            user_id=1, username="testuser", role="ADMIN", jti=jti
        )
        assert isinstance(token, str)
        assert len(token) > 0

    def test_create_refresh_token(self):
        jti = generate_jti()
        token = create_refresh_token(user_id=1, username="testuser", jti=jti)
        assert isinstance(token, str)
        assert len(token) > 0

    def test_decode_valid_token(self):
        jti = generate_jti()
        token = create_access_token(
            user_id=42, username="user1", role="OPERATOR", jti=jti
        )
        payload = decode_token(token)
        assert payload["user_id"] == 42
        assert payload["sub"] == "user1"
        assert payload["role"] == "OPERATOR"
        assert payload["jti"] == jti
        assert payload["type"] == "access"

    def test_decode_token_with_wrong_secret(self):
        jti = generate_jti()
        token = create_access_token(
            user_id=1, username="user", role="ADMIN", jti=jti
        )
        from jose import jwt, JWTError

        with pytest.raises(JWTError):
            jwt.decode(token, "wrong-secret-key", algorithms=[settings.JWT_ALGORITHM])

    def test_generate_jti_is_unique(self):
        jti1 = generate_jti()
        jti2 = generate_jti()
        assert jti1 != jti2
        assert len(jti1) == 36  # UUID4 format


class TestTokenTypes:
    """Tests for token type validation in payloads."""

    def test_access_token_has_type_access(self):
        jti = generate_jti()
        token = create_access_token(
            user_id=1, username="u", role="ADMIN", jti=jti
        )
        payload = decode_token(token)
        assert payload["type"] == "access"

    def test_refresh_token_has_type_refresh(self):
        jti = generate_jti()
        token = create_refresh_token(user_id=1, username="u", jti=jti)
        payload = decode_token(token)
        assert payload["type"] == "refresh"

    def test_refresh_token_has_no_role_field(self):
        jti = generate_jti()
        token = create_refresh_token(user_id=1, username="u", jti=jti)
        payload = decode_token(token)
        assert "role" not in payload
