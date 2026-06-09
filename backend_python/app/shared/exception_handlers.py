# =============================================================================
# Chuanliang Supply Chain System — Global Exception Handlers
# =============================================================================

import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.shared.exceptions import AppException, ValidationException
from app.shared.base_schema import ApiResponse
from app.config import settings

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """Register all global exception handlers on the FastAPI app."""

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
        logger.warning(
            "Application exception",
            extra={"code": exc.code, "error_message": exc.message, "path": request.url.path},
        )
        status_code = exc.code if exc.code < 500 else 500
        return JSONResponse(
            status_code=status_code,
            content=ApiResponse.error(exc.code, exc.message).model_dump(by_alias=True),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        errors = []
        for error in exc.errors():
            errors.append({
                "field": ".".join(str(loc) for loc in error["loc"]),
                "message": error["msg"],
                "type": error["type"],
            })
        logger.warning("Validation error", extra={"errors": errors})
        return JSONResponse(
            status_code=400,
            content=ApiResponse.error(400, "参数校验失败").model_dump(by_alias=True),
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content=ApiResponse.error(exc.status_code, exc.detail).model_dump(by_alias=True),
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.error(
            "Unhandled exception",
            exc_info=True,
            extra={"path": request.url.path, "error": str(exc)},
        )
        # In production, hide internal error details
        message = "服务器内部错误" if not settings.DEBUG else str(exc)
        return JSONResponse(
            status_code=500,
            content=ApiResponse.error(500, message).model_dump(by_alias=True),
        )
