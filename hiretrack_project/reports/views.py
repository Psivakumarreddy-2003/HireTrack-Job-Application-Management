from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from accounts.models import User
from jobs.models import Job
from applications.models import JobApplication
from interviews.models import Interview
from django.utils import timezone

class RecruiterDashboardView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        if request.user.role != User.RECRUITER: return Response({"detail": "Recruiters only."}, status=403)
        jobs = Job.objects.filter(recruiter=request.user)
        apps = JobApplication.objects.filter(job__recruiter=request.user)
        return Response({
            "total_jobs_posted": jobs.count(), "active_jobs": jobs.filter(is_active=True).count(),
            "total_applications": apps.count(), "shortlisted_candidates": apps.filter(status="Shortlisted").count(),
            "selected_candidates": apps.filter(status="Selected").count(),
            "rejected_candidates": apps.filter(status="Rejected").count(),
        })

class CandidateDashboardView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        if request.user.role != User.CANDIDATE: return Response({"detail": "Candidates only."}, status=403)
        apps = JobApplication.objects.filter(candidate=request.user)
        upcoming = Interview.objects.filter(application__candidate=request.user, scheduled_at__gte=timezone.now(), status__in=["Scheduled", "Rescheduled"])
        return Response({"total_applications": apps.count(), "shortlisted": apps.filter(status="Shortlisted").count(),
                         "selected": apps.filter(status="Selected").count(), "rejected": apps.filter(status="Rejected").count(),
                         "upcoming_interviews": Interview.objects.filter(pk__in=upcoming.values("pk")).count()})

class JobStatisticsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        jobs = Job.objects.all()
        if request.user.role == User.RECRUITER: jobs = jobs.filter(recruiter=request.user)
        data = jobs.annotate(application_count=Count("applications")).values("id", "title", "location", "application_count")
        return Response(list(data))
