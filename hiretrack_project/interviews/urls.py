from django.urls import path
from .views import InterviewCreateView, InterviewDetailView, MyInterviewsView, RescheduleInterviewView, CancelInterviewView, InterviewFeedbackView
urlpatterns = [
    path("interviews/", InterviewCreateView.as_view(), name="schedule-interview"),
    path("interviews/my-interviews/", MyInterviewsView.as_view(), name="my-interviews"),
    path("interviews/<int:pk>/", InterviewDetailView.as_view(), name="interview-detail"),
    path("interviews/<int:pk>/reschedule/", RescheduleInterviewView.as_view(), name="reschedule-interview"),
    path("interviews/<int:pk>/cancel/", CancelInterviewView.as_view(), name="cancel-interview"),
    path("interviews/<int:pk>/feedback/", InterviewFeedbackView.as_view(), name="interview-feedback"),
]
