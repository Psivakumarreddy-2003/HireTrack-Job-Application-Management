from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    CANDIDATE = "CANDIDATE"
    RECRUITER = "RECRUITER"
    ROLE_CHOICES = [(CANDIDATE, "Candidate"), (RECRUITER, "Recruiter")]
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    REQUIRED_FIELDS = ["email", "role"]

class CandidateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="candidate_profile")
    phone = models.CharField(max_length=20, blank=True)
    skills = models.TextField(blank=True)
    experience = models.PositiveIntegerField(default=0, help_text="Experience in years")
    location = models.CharField(max_length=100, blank=True)
    def __str__(self): return f"Candidate: {self.user.username}"

class RecruiterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="recruiter_profile")
    company_name = models.CharField(max_length=150)
    designation = models.CharField(max_length=100, blank=True)
    def __str__(self): return f"{self.company_name} - {self.user.username}"
