from django.conf import settings
from django.db import models
from django.db.models import UniqueConstraint
from jobs.models import Job

class JobApplication(models.Model):
    STATUS_CHOICES = [(s, s) for s in ["Applied", "Under Review", "Shortlisted", "Interview Scheduled", "Selected", "Rejected", "Withdrawn"]]
    candidate = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="applications")
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    resume = models.FileField(upload_to="resumes/")
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="Applied")
    applied_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [UniqueConstraint(fields=["candidate", "job"], name="unique_candidate_job_application")]
        ordering = ["-applied_at"]
    def __str__(self): return f"{self.candidate.username} - {self.job.title}"

class ApplicationHistory(models.Model):
    application = models.ForeignKey(JobApplication, on_delete=models.CASCADE, related_name="history")
    previous_status = models.CharField(max_length=30, blank=True)
    new_status = models.CharField(max_length=30)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    changed_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)
    class Meta: ordering = ["-changed_at"]
