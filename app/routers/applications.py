from fastapi import APIRouter, Depends, HTTPException
from app.schemas import ApplicationCreate, ApplicationStatusUpdate
from app.database import supabase
from app.auth import get_current_user, require_role

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/", dependencies=[Depends(require_role("job_seeker"))])
def apply_to_job(payload: ApplicationCreate, user: dict = Depends(get_current_user)):
    seeker = supabase.table("job_seekers").select("id").eq("user_id", user["id"]).execute()
    if not seeker.data:
        raise HTTPException(400, "Job seeker profile not found")

    jobseeker_id = seeker.data[0]["id"]

    existing = supabase.table("applications").select("id") \
        .eq("job_id", payload.job_id).eq("jobseeker_id", jobseeker_id).execute()
    if existing.data:
        raise HTTPException(400, "You already applied to this job")

    res = supabase.table("applications").insert({
        "job_id": payload.job_id,
        "jobseeker_id": jobseeker_id,
    }).execute()
    return res.data[0]


@router.get("/mine", dependencies=[Depends(require_role("job_seeker"))])
def my_applications(user: dict = Depends(get_current_user)):
    seeker = supabase.table("job_seekers").select("id").eq("user_id", user["id"]).execute()
    if not seeker.data:
        return []
    jobseeker_id = seeker.data[0]["id"]
    res = supabase.table("applications").select("*, jobs(*)").eq("jobseeker_id", jobseeker_id).execute()
    return res.data


@router.get("/job/{job_id}", dependencies=[Depends(require_role("recruiter"))])
def applications_for_job(job_id: str, user: dict = Depends(get_current_user)):
    res = supabase.table("applications").select("*, job_seekers(*)").eq("job_id", job_id).execute()
    return res.data


@router.patch("/{application_id}/status", dependencies=[Depends(require_role("recruiter"))])
def update_status(application_id: str, payload: ApplicationStatusUpdate, user: dict = Depends(get_current_user)):
    if payload.status not in ("applied", "shortlisted", "rejected", "hired"):
        raise HTTPException(400, "Invalid status")
    res = supabase.table("applications").update({"status": payload.status}).eq("id", application_id).execute()
    return res.data