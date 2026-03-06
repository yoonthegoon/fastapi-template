from collections.abc import Mapping
from typing import Any

from fastapi import HTTPException


class ClientError(HTTPException):
    status_code: int

    def __init__(
        self,
        detail: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        super().__init__(status_code=self.status_code, detail=detail, headers=headers)


class BadRequestError(ClientError):
    status_code = 400


class UnauthorizedError(ClientError):
    status_code = 401


class PaymentRequiredError(ClientError):
    status_code = 402


class ForbiddenError(ClientError):
    status_code = 403


class NotFoundError(ClientError):
    status_code = 404


class MethodNotAllowedError(ClientError):
    status_code = 405


class NotAcceptableError(ClientError):
    status_code = 406


class ProxyAuthenticationRequiredError(ClientError):
    status_code = 407


class RequestTimeoutError(ClientError):
    status_code = 408


class ConflictError(ClientError):
    status_code = 409


class GoneError(ClientError):
    status_code = 410


class LengthRequiredError(ClientError):
    status_code = 411


class PreconditionFailedError(ClientError):
    status_code = 412


class PayloadTooLargeError(ClientError):
    status_code = 413


class URITooLongError(ClientError):
    status_code = 414


class UnsupportedMediaTypeError(ClientError):
    status_code = 415


class RangeNotSatisfiableError(ClientError):
    status_code = 416


class ExpectationFailedError(ClientError):
    status_code = 417


class ImATeapotError(ClientError):
    status_code = 418


class UnprocessableEntityError(ClientError):
    status_code = 422


class TooEarlyError(ClientError):
    status_code = 425


class UpgradeRequiredError(ClientError):
    status_code = 426


class PreconditionRequiredError(ClientError):
    status_code = 428


class TooManyRequestsError(ClientError):
    status_code = 429


class RequestHeaderFieldsTooLargeError(ClientError):
    status_code = 431


class UnavailableForLegalReasonsError(ClientError):
    status_code = 451
