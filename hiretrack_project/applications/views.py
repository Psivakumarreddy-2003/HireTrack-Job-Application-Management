from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from accounts.models import User
from jobs.models import Job
from .models import JobApplication, ApplicationHistory
from .serializers import JobApplicationSerializer, ApplicationStatusSerializer, ApplicationHistorySerializer
from .permissions import IsCandidate, IsRecruiter
from drf_spectacular.utils import extend_schema
from rest_framework.parsers import MultiPartParser, FormParser

class ApplicationCreateView(generics.CreateAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = [IsCandidate]
    parser_classes = [MultiPartParser, FormParser]

class MyApplicationsView(generics.ListAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = [IsCandidate]
    def get_queryset(self): return JobApplication.objects.filter(candidate=self.request.user).select_related("job")

class ApplicationDetailView(generics.RetrieveAPIView):
    serializer_class = JobApplicationSerializer
    def get_queryset(self):
        user = self.request.user
        if user.role == User.CANDIDATE: return JobApplication.objects.filter(candidate=user)
        return JobApplication.objects.filter(job__recruiter=user)

class WithdrawApplicationView(APIView):
    permission_classes = [IsCandidate]
    def post(self, request, pk):
        app = get_object_or_404(JobApplication, pk=pk, candidate=request.user)
        if app.status not in ["Applied", "Under Review"]:
            return Response({"detail": "This application can no longer be withdrawn."}, status=400)
        old = app.status
        app.status = "Withdrawn"; app.save(update_fields=["status"])
        ApplicationHistory.objects.create(application=app, previous_status=old, new_status="Withdrawn", changed_by=request.user)
        return Response({"status": app.status})

class JobApplicationsView(generics.ListAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = [IsRecruiter]
    def get_queryset(self):
        job = get_object_or_404(Job, pk=self.kwargs["job_id"], recruiter=self.request.user)
        return JobApplication.objects.filter(job=job).select_related("candidate", "job")

class UpdateApplicationStatusView(APIView):
    permission_classes = [IsRecruiter]

    @extend_schema(
        request=ApplicationStatusSerializer,
        responses=JobApplicationSerializer
    )
    def patch(self, request, pk):
        app = get_object_or_404(JobApplication, pk=pk, job__recruiter=request.user)
        serializer = ApplicationStatusSerializer(data=request.data, context={"application": app})
        serializer.is_valid(raise_exception=True)
        old = app.status
        app.status = serializer.validated_data["status"]
        app.save(update_fields=["status"])
        ApplicationHistory.objects.create(application=app, previous_status=old, new_status=app.status,
                                           changed_by=request.user, note=serializer.validated_data.get("note", ""))
        return Response(JobApplicationSerializer(app).data)

class ApplicationHistoryView(generics.ListAPIView):
    serializer_class = ApplicationHistorySerializer
    def get_queryset(self):
        user = self.request.user
        qs = ApplicationHistory.objects.select_related("application", "application__job")
        if user.role == User.CANDIDATE: return qs.filter(application__candidate=user)
        return qs.filter(application__job__recruiter=user)
