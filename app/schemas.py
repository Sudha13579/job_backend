from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    role: str
    full_name: str
    user_id: str


class RecruiterProfile(BaseModel):
    company_name: str
    website: Optional[str] = None
    company_description: Optional[str] = None


class JobSeekerProfile(BaseModel):
    education: Optional[str] = None
    experience: Optional[str] = None
    skills: Optional[str] = None
    resume_url: Optional[str] = None


class JobCreate(BaseModel):
    title: str
    description: str
    requirements: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[str] = "full_time"
    salary_range: Optional[str] = None


class JobOut(JobCreate):
    id: str
    recruiter_id: str
    status: str
    created_at: datetime


class ApplicationCreate(BaseModel):
    job_id: str


class ApplicationStatusUpdate(BaseModel):
    status: str


class ChatRequest(BaseModel):
    question: str
    role_target: Optional[str] = "Software Engineer"


class ChatResponse(BaseModel):
    answer: str
    sources: list[str] = []