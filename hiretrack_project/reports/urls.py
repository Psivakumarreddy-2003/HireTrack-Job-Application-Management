from django.urls import path
from .views import RecruiterDashboardView, CandidateDashboardView, JobStatisticsView
urlpatterns = [
    path("recruiter-dashboard/", RecruiterDashboardView.as_view()),
    path("candidate-dashboard/", CandidateDashboardView.as_view()),
    path("job-statistics/", JobStatisticsView.as_view()),
]
