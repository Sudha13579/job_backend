# from fastapi import APIRouter, HTTPException
# from app.schemas import SignupRequest, LoginRequest, AuthResponse
# from app.database import supabase

# router = APIRouter(prefix="/auth", tags=["Auth"])


# @router.post("/signup", response_model=AuthResponse)
# def signup(payload: SignupRequest):
#     if payload.role not in ("job_seeker", "recruiter", "admin"):
#         raise HTTPException(400, "role must be job_seeker, recruiter, or admin")

#     auth_res = supabase.auth.sign_up(
#         {"email": payload.email, "password": payload.password}
#     )
#     if auth_res.user is None:
#         raise HTTPException(400, "Signup failed. Email may already be registered.")

#     user_id = auth_res.user.id

#     supabase.table("profiles").insert({
#         "id": user_id,
#         "full_name": payload.full_name,
#         "email": payload.email,
#         "role": payload.role,
#     }).execute()

#     if payload.role == "recruiter":
#         supabase.table("recruiters").insert({
#             "user_id": user_id,
#             "company_name": "Not set yet",
#         }).execute()
#     elif payload.role == "job_seeker":
#         supabase.table("job_seekers").insert({
#             "user_id": user_id,
#         }).execute()

#     login_res = supabase.auth.sign_in_with_password(
#         {"email": payload.email, "password": payload.password}
#     )

#     return AuthResponse(
#         access_token=login_res.session.access_token,
#         refresh_token=login_res.session.refresh_token,
#         role=payload.role,
#         full_name=payload.full_name,
#         user_id=user_id,
#     )


# @router.post("/login", response_model=AuthResponse)
# def login(payload: LoginRequest):
#     try:
#         res = supabase.auth.sign_in_with_password(
#             {"email": payload.email, "password": payload.password}
#         )
#     except Exception:
#         raise HTTPException(401, "Invalid email or password")

#     if res.user is None:
#         raise HTTPException(401, "Invalid email or password")

#     profile = supabase.table("profiles").select("*").eq("id", res.user.id).execute()
#     if not profile.data:
#         raise HTTPException(404, "Profile record missing for this user")

#     p = profile.data[0]
#     return AuthResponse(
#         access_token=res.session.access_token,
#         refresh_token=res.session.refresh_token,
#         role=p["role"],
#         full_name=p["full_name"],
#         user_id=res.user.id,
#     )
# from fastapi import APIRouter, HTTPException
# from app.schemas import SignupRequest, LoginRequest, AuthResponse
# from app.database import supabase

# router = APIRouter(prefix="/auth", tags=["Auth"])


# @router.post("/signup", response_model=AuthResponse)
# def signup(payload: SignupRequest):
#     if payload.role not in ("job_seeker", "recruiter", "admin"):
#         raise HTTPException(400, "role must be job_seeker, recruiter, or admin")

#     auth_res = supabase.auth.sign_up(
#         {"email": payload.email, "password": payload.password}
#     )
#     if auth_res.user is None:
#         raise HTTPException(400, "Signup failed. Email may already be registered.")

#     user_id = auth_res.user.id

#     # Check if a profile already exists for this user (can happen if signup
#     # was attempted before with the same email and partially completed)
#     existing_profile = supabase.table("profiles").select("id").eq("id", user_id).execute()
#     if existing_profile.data:
#         raise HTTPException(
#             400,
#             "An account with this email already exists. Please log in instead, "
#             "or use a different email address.",
#         )

#     supabase.table("profiles").insert({
#         "id": user_id,
#         "full_name": payload.full_name,
#         "email": payload.email,
#         "role": payload.role,
#     }).execute()

#     if payload.role == "recruiter":
#         supabase.table("recruiters").insert({
#             "user_id": user_id,
#             "company_name": "Not set yet",
#         }).execute()
#     elif payload.role == "job_seeker":
#         supabase.table("job_seekers").insert({
#             "user_id": user_id,
#         }).execute()

#     login_res = supabase.auth.sign_in_with_password(
#         {"email": payload.email, "password": payload.password}
#     )

#     return AuthResponse(
#         access_token=login_res.session.access_token,
#         refresh_token=login_res.session.refresh_token,
#         role=payload.role,
#         full_name=payload.full_name,
#         user_id=user_id,
#     )


# @router.post("/login", response_model=AuthResponse)
# def login(payload: LoginRequest):
#     try:
#         res = supabase.auth.sign_in_with_password(
#             {"email": payload.email, "password": payload.password}
#         )
#     except Exception:
#         raise HTTPException(401, "Invalid email or password")

#     if res.user is None:
#         raise HTTPException(401, "Invalid email or password")

#     profile = supabase.table("profiles").select("*").eq("id", res.user.id).execute()
#     if not profile.data:
#         raise HTTPException(404, "Profile record missing for this user")

#     p = profile.data[0]
#     return AuthResponse(
#         access_token=res.session.access_token,
#         refresh_token=res.session.refresh_token,
#         role=p["role"],
#         full_name=p["full_name"],
#         user_id=res.user.id,
    # )
from fastapi import APIRouter, HTTPException
from app.schemas import SignupRequest, LoginRequest, AuthResponse
from app.database import supabase

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup", response_model=AuthResponse)
def signup(payload: SignupRequest):
    if payload.role not in ("job_seeker", "recruiter", "admin"):
        raise HTTPException(400, "role must be job_seeker, recruiter, or admin")

    try:
        auth_res = supabase.auth.sign_up(
            {"email": payload.email, "password": payload.password}
        )
    except Exception as e:
        # Catches "User already registered" and any other Supabase auth error
        raise HTTPException(400, f"Signup failed: {str(e)}")

    if auth_res.user is None:
        raise HTTPException(400, "Signup failed. Email may already be registered.")

    user_id = auth_res.user.id

    existing_profile = supabase.table("profiles").select("id").eq("id", user_id).execute()
    if existing_profile.data:
        raise HTTPException(
            400,
            "An account with this email already exists. Please log in instead, "
            "or use a different email address.",
        )

    supabase.table("profiles").insert({
        "id": user_id,
        "full_name": payload.full_name,
        "email": payload.email,
        "role": payload.role,
    }).execute()

    if payload.role == "recruiter":
        supabase.table("recruiters").insert({
            "user_id": user_id,
            "company_name": "Not set yet",
        }).execute()
    elif payload.role == "job_seeker":
        supabase.table("job_seekers").insert({
            "user_id": user_id,
        }).execute()

    login_res = supabase.auth.sign_in_with_password(
        {"email": payload.email, "password": payload.password}
    )

    return AuthResponse(
        access_token=login_res.session.access_token,
        refresh_token=login_res.session.refresh_token,
        role=payload.role,
        full_name=payload.full_name,
        user_id=user_id,
    )


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest):
    try:
        res = supabase.auth.sign_in_with_password(
            {"email": payload.email, "password": payload.password}
        )
    except Exception:
        raise HTTPException(401, "Invalid email or password")

    if res.user is None:
        raise HTTPException(401, "Invalid email or password")

    profile = supabase.table("profiles").select("*").eq("id", res.user.id).execute()
    if not profile.data:
        raise HTTPException(404, "Profile record missing for this user")

    p = profile.data[0]
    return AuthResponse(
        access_token=res.session.access_token,
        refresh_token=res.session.refresh_token,
        role=p["role"],
        full_name=p["full_name"],
        user_id=res.user.id,
    )