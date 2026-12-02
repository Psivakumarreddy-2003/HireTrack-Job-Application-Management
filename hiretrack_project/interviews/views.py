from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.utils import timezone
from accounts.models import User
from applications.models import JobApplication, ApplicationHistory
from .models import Interview
from .serializers import InterviewSerializer

class InterviewCreateView(generics.CreateAPIView):
    serializer_class = InterviewSerializer
    permission_classes = [permissions.IsAuthenticated]
    def perform_create(self, serializer):
        interview = serializer.save(created_by=self.request.user)
        app = interview.application
        old = app.status
        app.status = "Interview Scheduled"; app.save(update_fields=["status"])
        ApplicationHistory.objects.create(application=app, previous_status=old, new_status=app.status, changed_by=self.request.user)

class InterviewDetailView(generics.RetrieveAPIView):
    serializer_class = InterviewSerializer
    def get_queryset(self):
        u = self.request.user
        if u.role == User.CANDIDATE: return Interview.objects.filter(application__candidate=u)
        return Interview.objects.filter(application__job__recruiter=u)

class MyInterviewsView(generics.ListAPIView):
    serializer_class = InterviewSerializer
    def get_queryset(self):
        u = self.request.user
        if u.role == User.CANDIDATE: return Interview.objects.filter(application__candidate=u)
        return Interview.objects.filter(application__job__recruiter=u)

class RescheduleInterviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def patch(self, request, pk):
        interview = get_object_or_404(Interview, pk=pk, application__job__recruiter=request.user)
        if interview.status == "Cancelled": return Response({"detail": "Cancelled interview cannot be rescheduled."}, status=400)
        serializer = InterviewSerializer(interview, data=request.data, partial=True, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save(status="Rescheduled")
        return Response(InterviewSerializer(interview).data)

class CancelInterviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request, pk):
        interview = get_object_or_404(Interview, pk=pk, application__job__recruiter=request.user)
        interview.status = "Cancelled"; interview.save(update_fields=["status"])
        return Response({"status": interview.status})

class InterviewFeedbackView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def patch(self, request, pk):
        interview = get_object_or_404(Interview, pk=pk, application__job__recruiter=request.user)
        interview.feedback = request.data.get("feedback", "")
        interview.status = "Completed"
        interview.save(update_fields=["feedback", "status"])
        return Response(InterviewSerializer(interview).data)
