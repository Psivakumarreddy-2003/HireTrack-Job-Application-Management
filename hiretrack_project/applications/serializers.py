from rest_framework import serializers
from django.utils import timezone
from .models import JobApplication, ApplicationHistory
from jobs.models import Job
from accounts.models import User
class JobApplicationSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)
    candidate_name = serializers.CharField(source="candidate.username", read_only=True)
    class Meta:
        model = JobApplication
        fields = ["id", "candidate", "candidate_name", "job", "job_title", "resume", "cover_letter", "status", "applied_at"]
        read_only_fields = ["candidate", "status", "applied_at"]
    def validate_resume(self, value):
        if not value.name.lower().endswith(".pdf"): raise serializers.ValidationError("Resume must be a PDF file.")
        if value.size > 5 * 1024 * 1024: raise serializers.ValidationError("Resume must be 5 MB or smaller.")
        return value
    def validate_job(self, job):
        if not job.is_active: raise serializers.ValidationError("This job is inactive.")
        if job.deadline < timezone.localdate(): raise serializers.ValidationError("Application deadline has passed.")
        user = self.context["request"].user
        if JobApplication.objects.filter(candidate=user, job=job).exists():
            raise serializers.ValidationError("You have already applied for this job.")
        return job
    def create(self, validated_data):
        return JobApplication.objects.create(candidate=self.context["request"].user, **validated_data)

class ApplicationHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationHistory
        fields = "__all__"

class ApplicationStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=[s for s, _ in JobApplication.STATUS_CHOICES])
    note = serializers.CharField(required=False, allow_blank=True)
    def validate_status(self, value):
        allowed = {
            "Applied": ["Under Review", "Rejected"],
            "Under Review": ["Shortlisted", "Rejected"],
            "Shortlisted": ["Interview Scheduled", "Rejected"],
            "Interview Scheduled": ["Selected", "Rejected"],
        }
        app = self.context["application"]
        if value not in allowed.get(app.status, []):
            raise serializers.ValidationError(f"Transition from {app.status} to {value} is not allowed.")
        return value
