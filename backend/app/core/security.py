
import os
import secrets

from fastapi import HTTPException, status


def generate_secure_token(length: int = 32) -> str:
    if length < 16:
        raise ValueError("Token length must be at least 16 characters")

    return secrets.token_urlsafe(length)


def require_api_secret(provided_secret: str | None) -> None:
    expected_secret = os.getenv("SIB_ADMIN_API_SECRET")

    if not expected_secret:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Security configuration unavailable"
        )

    if not provided_secret or not secrets.compare_digest(
        provided_secret, expected_secret
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized"
        )
