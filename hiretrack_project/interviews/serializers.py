from rest_framework import serializers
from django.utils import timezone
from .models import Interview
from applications.models import JobApplication
class InterviewSerializer(serializers.ModelSerializer):
    candidate_name = serializers.CharField(source="application.candidate.username", read_only=True)
    job_title = serializers.CharField(source="application.job.title", read_only=True)
    class Meta:
        model = Interview
        fields = "__all__"
        read_only_fields = ["created_by", "feedback", "status"]
    def validate_application(self, app):
        if app.status != "Shortlisted": raise serializers.ValidationError("Only shortlisted candidates can be scheduled.")
        if app.job.recruiter_id != self.context["request"].user.id: raise serializers.ValidationError("You do not own this job.")
        if app.interviews.filter(status__in=["Scheduled", "Rescheduled"]).exists():
            raise serializers.ValidationError("An active interview already exists for this application.")
        return app
    def validate_scheduled_at(self, value):
        if value <= timezone.now(): raise serializers.ValidationError("Interview date must be in the future.")
        return value
    def validate(self, attrs):
        kind = attrs.get("interview_type", getattr(self.instance, "interview_type", None))
        link = attrs.get("meeting_link", getattr(self.instance, "meeting_link", ""))
        location = attrs.get("location", getattr(self.instance, "location", ""))
        if kind == "Online" and not link: raise serializers.ValidationError({"meeting_link": "Meeting link is required for online interviews."})
        if kind == "Offline" and not location: raise serializers.ValidationError({"location": "Location is required for offline interviews."})
        return attrs
