# from fastapi import Depends, HTTPException, status
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# from jose import jwt, JWTError

# from app.config import SUPABASE_JWT_SECRET, JWT_ALGORITHM
# from app.database import supabase

# bearer_scheme = HTTPBearer()


# def decode_token(token: str) -> dict:
#     try:
#         payload = jwt.decode(
#             token,
#             SUPABASE_JWT_SECRET,
#             algorithms=[JWT_ALGORITHM],
#             audience="authenticated",
#         )
#         return payload
#     except JWTError:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid or expired token",
#         )


# async def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
# ) -> dict:
#     token = credentials.credentials
#     payload = decode_token(token)

#     user_id = payload.get("sub")
#     email = payload.get("email")

#     if user_id is None:
#         raise HTTPException(status_code=401, detail="Token missing user id")

#     result = supabase.table("profiles").select("*").eq("id", user_id).execute()
#     if not result.data:
#         raise HTTPException(status_code=404, detail="Profile not found")

#     profile = result.data[0]
#     return {
#         "id": user_id,
#         "email": email,
#         "role": profile["role"],
#         "full_name": profile.get("full_name"),
#     }


# def require_role(*allowed_roles: str):
#     async def role_checker(user: dict = Depends(get_current_user)) -> dict:
#         if user["role"] not in allowed_roles:
#             raise HTTPException(
#                 status_code=status.HTTP_403_FORBIDDEN,
#                 detail=f"Requires one of roles: {allowed_roles}",
#             )
#         return user

#     return role_checker
# """
# JWT AUTHENTICATION (Supabase + FastAPI) -- verified via Supabase directly
# --------------------------------------------------------------------------
# Instead of manually decoding the JWT ourselves (which requires knowing the
# exact signing algorithm/secret your project uses -- and Supabase has two
# different systems: legacy HS256 shared secret, or newer asymmetric ES256
# keys), we simply ask Supabase's own Auth server to verify the token for us
# via supabase.auth.get_user(token). This works no matter which signing
# method your project uses.
# """
# from fastapi import Depends, HTTPException, status
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# from app.database import supabase

# bearer_scheme = HTTPBearer()


# async def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
# ) -> dict:
#     token = credentials.credentials

#     try:
#         user_response = supabase.auth.get_user(token)
#     except Exception:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid or expired token",
#         )

#     if user_response is None or user_response.user is None:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid or expired token",
#         )

#     user_id = user_response.user.id
#     email = user_response.user.email

#     result = supabase.table("profiles").select("*").eq("id", user_id).execute()
#     if not result.data:
#         raise HTTPException(status_code=404, detail="Profile not found")

#     profile = result.data[0]
#     return {
#         "id": user_id,
#         "email": email,
#         "role": profile["role"],
#         "full_name": profile.get("full_name"),
#     }


# def require_role(*allowed_roles: str):
#     async def role_checker(user: dict = Depends(get_current_user)) -> dict:
#         if user["role"] not in allowed_roles:
#             raise HTTPException(
#                 status_code=status.HTTP_403_FORBIDDEN,
#                 detail=f"Requires one of roles: {allowed_roles}",
#             )
#         return user

#     return role_checker
"""
JWT verification done via a direct, independent HTTP call to Supabase's
Auth API -- completely separate from the `supabase` client used for
database table operations. This avoids a known issue where calling
`.auth` methods on a shared client can change which identity subsequent
`.table()` calls run as, accidentally triggering RLS instead of using
the service_role's full access.
"""
import httpx
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.config import SUPABASE_URL, SUPABASE_ANON_KEY
from app.database import supabase

bearer_scheme = HTTPBearer()


def _verify_token_with_supabase(token: str) -> dict | None:
    try:
        response = httpx.get(
            f"{SUPABASE_URL}/auth/v1/user",
            headers={
                "Authorization": f"Bearer {token}",
                "apikey": SUPABASE_ANON_KEY,
            },
            timeout=10.0,
        )
    except Exception:
        return None

    if response.status_code != 200:
        return None

    return response.json()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> dict:
    token = credentials.credentials
    user_data = _verify_token_with_supabase(token)

    if user_data is None or "id" not in user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    user_id = user_data["id"]
    email = user_data.get("email")

    # This uses the shared `supabase` client, which is ONLY ever used for
    # .table() operations with the service_role key -- never .auth methods --
    # so it always has full access, bypassing RLS as intended.
    result = supabase.table("profiles").select("*").eq("id", user_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile = result.data[0]
    return {
        "id": user_id,
        "email": email,
        "role": profile["role"],
        "full_name": profile.get("full_name"),
    }


def require_role(*allowed_roles: str):
    async def role_checker(user: dict = Depends(get_current_user)) -> dict:
        if user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Requires one of roles: {allowed_roles}",
            )
        return user

    return role_checker