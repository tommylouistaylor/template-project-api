"""Test the FastAPI app"""

from unittest.mock import AsyncMock, MagicMock, Mock, patch

import pytest
from fastapi.testclient import TestClient

from app.main import add_auth_middleware, app, log_request

client = TestClient(app)


class TestAddAuthMiddleware:
    """Test the add_auth_middleware function"""

    def test_add_auth_middleware_no_auth(self):
        """Assert no auth is added"""
        mock_app = MagicMock()
        auth_type = None
        add_auth_middleware(app=mock_app, auth_type=auth_type)

        mock_app.add_middleware.assert_not_called()

    def test_add_auth_middleware_basic_auth(self):
        """Assert no auth is added"""
        mock_app = MagicMock()
        auth_type = "basic"
        add_auth_middleware(app=mock_app, auth_type=auth_type)

        mock_app.add_middleware.assert_not_called()

    def test_add_auth_middleware_oauth2(self):
        """Assert auth is added"""
        mock_app = MagicMock()
        auth_type = "oauth2"
        add_auth_middleware(app=mock_app, auth_type=auth_type)

        mock_app.add_middleware.assert_called()


class TestLogRequest:
    """Test the log_request function"""

    @patch("app.main.AUTH_TYPE", "oauth2")
    @patch("app.main.decode_jwt")
    @pytest.mark.asyncio
    async def test_log_request(self, mock_decode_jwt: Mock):
        """Assert the expected calls are made"""
        request = AsyncMock()
        call_next = AsyncMock()
        mock_decode_jwt.return_value = {"preferred_username": "user1"}

        request.headers = {"Authorization": "Bearer 123"}

        response = await log_request(request=request, call_next=call_next)

        assert response
        call_next.assert_called_with(request)

    @patch("app.main.AUTH_TYPE", "oauth2")
    @pytest.mark.asyncio
    async def test_log_request_decode_error(self):
        """Assert the expected calls are made"""
        request = AsyncMock()
        call_next = AsyncMock()

        request.headers = {"Authorization": "Bearer 123"}

        response = await log_request(request=request, call_next=call_next)

        assert response
        call_next.assert_called_with(request)

    @patch("app.main.AUTH_TYPE", "oauth2")
    @patch("app.main.decode_jwt")
    @pytest.mark.asyncio
    async def test_log_request_exception(self, mock_decode_jwt: Mock):
        """Assert the expected calls are made"""
        request = AsyncMock()
        call_next = AsyncMock()
        mock_decode_jwt.side_effect = ValueError()

        request.headers = {"Authorization": "123"}

        response = await log_request(request=request, call_next=call_next)

        assert response
        call_next.assert_called_with(request)


class TestRoot:  # pylint: disable=too-few-public-methods
    """Test the root path"""

    def test_root(self):
        """Assert the expected response is returned"""
        response = client.get("/")

        assert response.status_code == 200
        assert (
            response.text
            == "The API is running. View the documentation at <a href='/docs'>/docs</a>"
        )


class TestDocs:  # pylint: disable=too-few-public-methods
    """Test the path to the docs"""

    @patch("app.main.get_swagger_ui_html")
    def test_get_docs(self, mock_get_swag):
        """Assert the get swagger UI is called"""
        client.get("/docs")

        mock_get_swag.assert_called_with(
            openapi_url=app.openapi_url,
            title=app.title + " - Swagger UI",
            oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
            swagger_js_url="/static/swagger-ui-bundle.js",
            swagger_css_url="/static/swagger-ui.css",
            swagger_favicon_url="/static/favicon.png",
        )

    @patch("app.main.get_swagger_ui_oauth2_redirect_html")
    def test_ui_redirect(self, mock_redirect):
        """Assert the oauth2 redirect is called"""
        client.get(app.swagger_ui_oauth2_redirect_url)  # type: ignore

        mock_redirect.assert_called()


class TestHealth:  # pylint: disable=too-few-public-methods
    """Test the health of the app"""

    def test_health(self):
        """Assert the response"""
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "up", "version": client.app.version}  # type: ignore
