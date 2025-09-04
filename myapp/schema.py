from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class UserSignupSchema(BaseModel):
    email: EmailStr
    password: str
    user_type: str  # 'candidate' or 'recruiter'

class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class JobCreateSchema(BaseModel):
    title: str
    description: str


class JobOutSchema(BaseModel):
    id: int
    title: str
    description: str
    recruiter_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class JobApplySchema(BaseModel):
    job_id: int


class AppliedJobSchema(BaseModel):
    job_id: int
    title: str
    description: str
    applied_at: datetime

    class Config:
        from_attributes = True


class ApplicantSchema(BaseModel):
    candidate_id: int
    candidate_email: EmailStr
    applied_at: datetime

    class Config:
        from_attributes = True
