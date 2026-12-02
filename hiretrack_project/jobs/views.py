from rest_framework import viewsets, permissions
from django.utils import timezone
from .models import Job
from .serializers import JobSerializer
from .permissions import JobPermission
from accounts.models import User
class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    permission_classes = [JobPermission]
    search_fields = ["title", "description", "requirements", "location"]
    filterset_fields = ["location", "job_type", "is_active"]
    ordering_fields = ["created_at", "deadline", "salary"]
    def get_queryset(self):
        qs = Job.objects.select_related("recruiter")
        user = self.request.user
        if user.is_authenticated and user.role == User.RECRUITER:
            if self.action in ["update", "partial_update", "destroy"]: return qs.filter(recruiter=user)
            return qs.filter(is_active=True, deadline__gte=timezone.localdate()) | qs.filter(recruiter=user)
        return qs.filter(is_active=True, deadline__gte=timezone.localdate())
    def perform_create(self, serializer): serializer.save(recruiter=self.request.user)
    def perform_destroy(self, instance):
        if instance.applications.exists():
            instance.is_active = False
            instance.save(update_fields=["is_active"])
        else:
            instance.delete()
