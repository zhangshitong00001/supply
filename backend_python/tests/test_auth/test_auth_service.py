# =============================================================================
# Chuanliang Supply Chain System — Auth Service Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from decimal import Decimal

from app.auth.services import AuthService
from app.auth.schemas import (
    LoginRequest,
    RegisterRequest,
    ChangePasswordRequest,
    UserCreateRequest,
    UserUpdateRequest,
    UserResponse,
    LoginResponse,
)
from app.shared.exceptions import (
    UnauthorizedException,
    NotFoundException,
    DuplicateResourceException,
    ValidationException,
)


@pytest.fixture
def mock_db():
    return AsyncMock()


@pytest.fixture
def mock_user():
    user = MagicMock()
    user.id = 1
    user.user_no = "USR001"
    user.username = "testuser"
    user.password_hash = "$2b$12$LJ3m4ys3GZfnYMzvI5O20eXwHqKEBh7mK5XGVP5RUfFBE8V8N.yeu"  # fake bcrypt hash
    user.display_name = "测试用户"
    user.role_type = "OPERATOR"
    user.department = None
    user.phone = None
    user.email = None
    user.is_active = True
    user.last_login_at = None
    user.created_at = None
    return user


class TestAuthServiceLogin:
    @pytest.mark.asyncio
    async def test_login_success(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.session_manager = AsyncMock()
            service.request_ip = "127.0.0.1"

            service.user_repo.get_by_username.return_value = mock_user

            with patch("app.auth.services.verify_password", return_value=True):
                with patch("app.auth.services.create_access_token", return_value="access_token_xxx"):
                    with patch("app.auth.services.create_refresh_token", return_value="refresh_token_xxx"):
                        service.session_manager.create_session.return_value = "jti_123"

                        request = LoginRequest(username="testuser", password="correct_password")
                        result = await service.login(request)

                        assert isinstance(result, LoginResponse)
                        assert result.access_token == "access_token_xxx"
                        assert result.refresh_token == "refresh_token_xxx"
                        assert result.user.username == "testuser"

    @pytest.mark.asyncio
    async def test_login_user_not_found(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.get_by_username.return_value = None

            request = LoginRequest(username="nonexistent", password="password123")
            with pytest.raises(UnauthorizedException, match="用户名或密码错误"):
                await service.login(request)

    @pytest.mark.asyncio
    async def test_login_user_disabled(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            mock_user.is_active = False
            service.user_repo.get_by_username.return_value = mock_user

            request = LoginRequest(username="testuser", password="password123")
            with pytest.raises(UnauthorizedException, match="禁用"):
                await service.login(request)

    @pytest.mark.asyncio
    async def test_login_wrong_password(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.get_by_username.return_value = mock_user

            with patch("app.auth.services.verify_password", return_value=False):
                request = LoginRequest(username="testuser", password="wrong_password")
                with pytest.raises(UnauthorizedException, match="用户名或密码错误"):
                    await service.login(request)


class TestAuthServiceRegister:
    @pytest.mark.asyncio
    async def test_register_success(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.username_exists.return_value = False
            service.user_repo.create = AsyncMock()
            service.user_repo.create.return_value = MagicMock(
                id=2, user_no="USRABC123", username="newuser",
                display_name="新用户", role_type="OPERATOR",
                email=None, phone=None, is_active=True,
                last_login_at=None, created_at=None,
                department=None,
            )

            request = RegisterRequest(
                username="newuser",
                password="Abc12345",
                display_name="新用户",
            )
            result = await service.register(request)
            assert isinstance(result, UserResponse)
            assert result.username == "newuser"

    @pytest.mark.asyncio
    async def test_register_duplicate_username(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.username_exists.return_value = True

            request = RegisterRequest(
                username="existing",
                password="Abc12345",
                display_name="重复用户",
            )
            with pytest.raises(DuplicateResourceException):
                await service.register(request)


class TestAuthServiceChangePassword:
    @pytest.mark.asyncio
    async def test_change_password_wrong_old(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.session_manager = AsyncMock()

            with patch("app.auth.services.verify_password", return_value=False):
                with pytest.raises(ValidationException, match="原密码不正确"):
                    await service.change_password(mock_user, "wrong_old", "NewPass123")

    @pytest.mark.asyncio
    async def test_change_password_success(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.update = AsyncMock()
            service.session_manager = AsyncMock()
            service.session_manager.on_password_changed = AsyncMock()

            with patch("app.auth.services.verify_password", return_value=True):
                with patch("app.auth.services.hash_password", return_value="new_hash"):
                    await service.change_password(mock_user, "correct_old", "NewPass123")

                    service.session_manager.on_password_changed.assert_called_once_with(mock_user.id)


class TestAuthServiceUserCRUD:
    @pytest.mark.asyncio
    async def test_create_user_duplicate(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.username_exists.return_value = True

            request = UserCreateRequest(
                username="existing",
                password="Abc12345",
                display_name="重复",
            )
            with pytest.raises(DuplicateResourceException):
                await service.create_user(request)

    @pytest.mark.asyncio
    async def test_get_user_not_found(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.get_by_id.return_value = None

            with pytest.raises(NotFoundException):
                await service.get_user(999)

    @pytest.mark.asyncio
    async def test_update_user_not_found(self, mock_db):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.get_by_id.return_value = None

            request = UserUpdateRequest(display_name="新名字")
            with pytest.raises(NotFoundException):
                await service.update_user(999, request)

    @pytest.mark.asyncio
    async def test_toggle_user_status_disable_revokes_sessions(self, mock_db, mock_user):
        with patch.object(AuthService, "__init__", lambda self, db, ip="": None):
            service = AuthService.__new__(AuthService)
            service.db = mock_db
            service.user_repo = AsyncMock()
            service.user_repo.get_by_id.return_value = mock_user
            service.user_repo.update = AsyncMock(return_value=mock_user)
            service.session_manager = AsyncMock()
            service.session_manager.on_password_changed = AsyncMock()

            result = await service.toggle_user_status(1, is_active=False)

            service.session_manager.on_password_changed.assert_called_once_with(1)
