from fastapi import HTTPException, Header
from typing import Optional
import jwt
from jwt import PyJWKClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BETTER_AUTH_URL = os.getenv("BETTER_AUTH_URL", "http://localhost:3000")
JWKS_URI = f"{BETTER_AUTH_URL.rstrip('/')}/api/auth/jwks"

# Cache JWKS client
_jwks_client: Optional[PyJWKClient] = None

def _get_jwks_client() -> PyJWKClient:
    global _jwks_client
    if _jwks_client is None:
        _jwks_client = PyJWKClient(JWKS_URI)
    return _jwks_client

def get_current_user(authorization: Optional[str] = Header(None, alias="Authorization")):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="No token")

    token = authorization[7:].strip()
    if not token:
        raise HTTPException(status_code=401, detail="No token")

    try:
        jwks_client = _get_jwks_client()
        signing_key = jwks_client.get_signing_key_from_jwt(token)
        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["EdDSA", "ES256", "RS256"],
            options={"verify_aud": False, "verify_iss": False}
        )
        user_id = payload.get("id") or payload.get("sub")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return str(user_id)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

def get_current_user_id(authorization: Optional[str] = Header(None, alias="Authorization")) -> int:
    """
    Get the current user ID as an integer from the JWT token.
    This is useful for database operations that require integer user IDs.
    """
    user_id_str = get_current_user(authorization)
    try:
        user_id_int = int(user_id_str)
        return user_id_int
    except ValueError:
        # If the user ID is not an integer, we might need to look it up in the database
        # For now, we'll raise an exception since our system expects integer IDs
        raise HTTPException(status_code=401, detail="Invalid user ID format")