# router.py

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from myapp.models import Job, JobApplication, User
from myapp.schema import (
    ApplicantSchema, AppliedJobSchema, JobApplySchema,
    JobCreateSchema, JobOutSchema, UserLoginSchema, UserSignupSchema
)
from myapp.auth import create_access_token, get_current_user

router = APIRouter()


# Auth Endpoints

@router.post("/signup")
def signup(data: UserSignupSchema):
    if User.objects.filter(email=data.email).exists():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User.objects.create(
        email=data.email,
        user_type=data.user_type,
        password=data.password  # NOT hashed (per your request)
    )
    return {"message": "Signup successful", "user_id": user.id}


@router.post("/login")
def login(data: UserLoginSchema):
    try:
        user = User.objects.get(email=data.email)
        if user.password != data.password:
            raise Exception()
    except:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": user.id})
    return {"access_token": token, "user_type": user.user_type}


# Candidate Endpoints

@router.get("/jobs", response_model=List[JobOutSchema])
def list_jobs():
    return Job.objects.all()


@router.post("/apply")
def apply_to_job(data: JobApplySchema, user: User = Depends(get_current_user)):
    if user.user_type != "candidate":
        raise HTTPException(status_code=403, detail="Only candidates can apply")

    job = Job.objects.filter(id=data.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    if JobApplication.objects.filter(candidate=user, job=job).exists():
        raise HTTPException(status_code=400, detail="Already applied to this job")

    JobApplication.objects.create(candidate=user, job=job)

    print(f"Email sent to {user.email} and {job.recruiter.email}: Applied to '{job.title}'")
    return {"message": f"Applied to job: {job.title}"}


@router.get("/applied", response_model=List[AppliedJobSchema])
def list_applied_jobs(user: User = Depends(get_current_user)):
    if user.user_type != "candidate":
        raise HTTPException(status_code=403, detail="Only candidates can view applied jobs")

    apps = JobApplication.objects.filter(candidate=user).select_related("job")
    return [
        AppliedJobSchema(
            job_id=app.job.id,
            title=app.job.title,
            description=app.job.description,
            applied_at=app.applied_at
        )
        for app in apps
    ]


# Recruiter Endpoints
@router.post("/jobs")
def post_job(data: JobCreateSchema, user: User = Depends(get_current_user)):
    if user.user_type != "recruiter":
        raise HTTPException(status_code=403, detail="Only recruiters can post jobs")

    job = Job.objects.create(
        recruiter=user,
        title=data.title,
        description=data.description
    )
    return {"message": "Job posted", "job_id": job.id}


@router.get("/applicants/{job_id}", response_model=List[ApplicantSchema])
def view_applicants(job_id: int, user: User = Depends(get_current_user)):
    if user.user_type != "recruiter":
        raise HTTPException(status_code=403, detail="Only recruiters can view applicants")

    job = Job.objects.filter(id=job_id, recruiter=user).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found or not owned by recruiter")

    apps = JobApplication.objects.filter(job=job).select_related("candidate")
    return [
        ApplicantSchema(
            candidate_id=app.candidate.id,
            candidate_email=app.candidate.email,
            applied_at=app.applied_at
        )
        for app in apps
    ]
