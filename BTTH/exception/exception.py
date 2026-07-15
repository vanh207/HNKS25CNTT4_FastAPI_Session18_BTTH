from fastapi import FastAPI, HTTPException, status
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from responds import FailRespond
from typing import cast, Any

def handler_exception(app: FastAPI):
    @app.exception_handler(HTTPException)
    def http_handler_exception(request: Request, exc: HTTPException):
        if isinstance(exc.detail, dict):
            detail = cast(dict[str,  Any], exc.detail)
            message = detail["message"]
            error = detail["error"]
        else:
            message = exc.detail
            error = "Có lỗi !"
        return JSONResponse(
            status_code= exc.status_code,
            content= FailRespond(
                status_code= exc.status_code,
                message=message,
                error=error,
                request=request.url.path
            ).model_dump(mode="json")
        )
    @app.exception_handler(RequestValidationError)
    def validate_handler_exception(request: Request, exc: RequestValidationError):
        error = cast(list[dict[str, str]], exc.errors())
        return JSONResponse(
            status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
            content= FailRespond(
                status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
                message="Lỗi về thiếu trường và validate dữ liệu",
                error=error,
                request=request.url.path
            ).model_dump(mode="json")
        )
    @app.exception_handler(Exception)
    def global_handler_exception(request: Request, exc: Exception):
        return JSONResponse(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            content= FailRespond(
                status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                message="Lỗi về mạng luới",
                error="INTERNAL_SERVER_ERROR",
                request=request.url.path
            ).model_dump(mode="json")
        )