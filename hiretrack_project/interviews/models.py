from django.db import models
from applications.models import JobApplication
from django.conf import settings
class Interview(models.Model):
    TYPES = [("Online", "Online"), ("Offline", "Offline")]
    STATUSES = [("Scheduled", "Scheduled"), ("Rescheduled", "Rescheduled"), ("Cancelled", "Cancelled"), ("Completed", "Completed")]
    application = models.ForeignKey(JobApplication, on_delete=models.CASCADE, related_name="interviews")
    scheduled_at = models.DateTimeField()
    interview_type = models.CharField(max_length=20, choices=TYPES)
    meeting_link = models.CharField(max_length=500, blank=True)
    location = models.CharField(max_length=250, blank=True)
    feedback = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUSES, default="Scheduled")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="scheduled_interviews")
    def __str__(self): return f"Interview for application #{self.application_id}"
