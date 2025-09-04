from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# User registration/login
class UserSignupSchema(BaseModel):
    email: EmailStr
    password: str
    user_type: str  # 'candidate' or 'recruiter'

class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str

# Job creation by recruiter
class JobCreateSchema(BaseModel):
    title: str
    description: str

# Job output
class JobOutSchema(BaseModel):
    id: int
    title: str
    description: str
    recruiter_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Apply to job
class JobApplySchema(BaseModel):
    job_id: int

# Show applied jobs (for candidates)
class AppliedJobSchema(BaseModel):
    job_id: int
    title: str
    description: str
    applied_at: datetime

    class Config:
        from_attributes = True

# Show applicants (for recruiters)
class ApplicantSchema(BaseModel):
    candidate_id: int
    candidate_email: EmailStr
    applied_at: datetime

    class Config:
        from_attributes = True
