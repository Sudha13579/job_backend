from fastapi import APIRouter, Depends, HTTPException
from app.schemas import RecruiterProfile, JobSeekerProfile
from app.database import supabase
from app.auth import get_current_user, require_role

router = APIRouter(tags=["Profiles"])


@router.get("/recruiters/me", dependencies=[Depends(require_role("recruiter"))])
def get_my_recruiter_profile(user: dict = Depends(get_current_user)):
    res = supabase.table("recruiters").select("*").eq("user_id", user["id"]).execute()
    if not res.data:
        raise HTTPException(404, "Recruiter profile not found")
    return res.data[0]


@router.put("/recruiters/me", dependencies=[Depends(require_role("recruiter"))])
def update_my_recruiter_profile(payload: RecruiterProfile, user: dict = Depends(get_current_user)):
    res = supabase.table("recruiters").update(payload.dict()).eq("user_id", user["id"]).execute()
    return res.data


@router.get("/job-seekers/me", dependencies=[Depends(require_role("job_seeker"))])
def get_my_seeker_profile(user: dict = Depends(get_current_user)):
    res = supabase.table("job_seekers").select("*").eq("user_id", user["id"]).execute()
    if not res.data:
        raise HTTPException(404, "Job seeker profile not found")
    return res.data[0]


@router.put("/job-seekers/me", dependencies=[Depends(require_role("job_seeker"))])
def update_my_seeker_profile(payload: JobSeekerProfile, user: dict = Depends(get_current_user)):
    res = supabase.table("job_seekers").update(payload.dict()).eq("user_id", user["id"]).execute()
    return res.data


@router.get("/admin/users", dependencies=[Depends(require_role("admin"))])
def list_all_users(user: dict = Depends(get_current_user)):
    res = supabase.table("profiles").select("*").execute()
    return res.data


@router.get("/admin/jobs", dependencies=[Depends(require_role("admin"))])
def list_all_jobs(user: dict = Depends(get_current_user)):
    res = supabase.table("jobs").select("*").execute()
    return res.data


@router.delete("/admin/users/{profile_id}", dependencies=[Depends(require_role("admin"))])
def delete_user(profile_id: str, user: dict = Depends(get_current_user)):
    supabase.table("profiles").delete().eq("id", profile_id).execute()
    return {"message": "User deleted"}