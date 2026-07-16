from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth_routes, jobs, applications, profiles, chatbot

app = FastAPI(title="Job Portal API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(jobs.router)
app.include_router(applications.router)
app.include_router(profiles.router)
app.include_router(chatbot.router)


@app.get("/")
def root():
    return {"message": "Job Portal API is running"}