from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Custom user model with only email/password and user type
class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('candidate', 'Candidate'),
        ('recruiter', 'Recruiter'),
    )
    username = None  # Remove username field
    email = models.EmailField(unique=True)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"{self.email} ({self.user_type})"

# Job posted by recruiters
class Job(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'user_type': 'recruiter'})
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

# Application made by candidates to jobs
class JobApplication(models.Model):
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'user_type': 'candidate'})
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('candidate', 'job')
