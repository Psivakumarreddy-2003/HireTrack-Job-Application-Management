from rest_framework import serializers
from django.utils import timezone
from .models import Job
from accounts.models import User
class JobSerializer(serializers.ModelSerializer):
    recruiter_name = serializers.CharField(source="recruiter.username", read_only=True)
    class Meta:
        model = Job
        fields = "__all__"
        read_only_fields = ["recruiter", "created_at"]
    def validate_deadline(self, value):
        if value < timezone.localdate(): raise serializers.ValidationError("Deadline cannot be in the past.")
        return value
