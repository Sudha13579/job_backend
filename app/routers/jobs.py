from fastapi import APIRouter, Depends, HTTPException
from app.schemas import JobCreate
from app.database import supabase
from app.auth import get_current_user, require_role

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("/")
def list_jobs(user: dict = Depends(get_current_user)):
    res = supabase.table("jobs").select("*").eq("status", "open").execute()
    return res.data


@router.get("/{job_id}")
def get_job(job_id: str, user: dict = Depends(get_current_user)):
    res = supabase.table("jobs").select("*").eq("id", job_id).execute()
    if not res.data:
        raise HTTPException(404, "Job not found")
    return res.data[0]


@router.post("/", dependencies=[Depends(require_role("recruiter"))])
def create_job(payload: JobCreate, user: dict = Depends(get_current_user)):
    recruiter = supabase.table("recruiters").select("id").eq("user_id", user["id"]).execute()
    if not recruiter.data:
        raise HTTPException(400, "Recruiter profile not found")

    recruiter_id = recruiter.data[0]["id"]
    data = payload.dict()
    data["recruiter_id"] = recruiter_id

    res = supabase.table("jobs").insert(data).execute()
    return res.data[0]


@router.get("/mine/list", dependencies=[Depends(require_role("recruiter"))])
def my_jobs(user: dict = Depends(get_current_user)):
    recruiter = supabase.table("recruiters").select("id").eq("user_id", user["id"]).execute()
    if not recruiter.data:
        return []
    recruiter_id = recruiter.data[0]["id"]
    res = supabase.table("jobs").select("*").eq("recruiter_id", recruiter_id).execute()
    return res.data


@router.patch("/{job_id}/close", dependencies=[Depends(require_role("recruiter"))])
def close_job(job_id: str, user: dict = Depends(get_current_user)):
    res = supabase.table("jobs").update({"status": "closed"}).eq("id", job_id).execute()
    return res.data


@router.delete("/{job_id}", dependencies=[Depends(require_role("recruiter", "admin"))])
def delete_job(job_id: str, user: dict = Depends(get_current_user)):
    supabase.table("jobs").delete().eq("id", job_id).execute()
    return {"message": "Job deleted"}