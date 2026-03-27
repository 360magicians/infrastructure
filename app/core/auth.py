import os
from fastapi import Request, HTTPException, Depends
import jwt

DEAFAUTH_SECRET = os.environ.get("DEAFAUTH_SECRET", "mock_secret")

async def verify_deafauth_token(request: Request):
    """Dependency for DeafAUTH token validation."""
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
         # During mock development, we'll bypass if it's a test
         if os.environ.get("TEST_MODE") == "True":
              return {"user_id": "test_user", "role": "developer"}
         raise HTTPException(status_code=401, detail="Invalid or missing DeafAUTH token.")

    token = auth_header.split(" ")[1]
    try:
         payload = jwt.decode(token, DEAFAUTH_SECRET, algorithms=["HS256"])
         return payload
    except jwt.ExpiredSignatureError:
         raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
         raise HTTPException(status_code=401, detail="Invalid token.")
