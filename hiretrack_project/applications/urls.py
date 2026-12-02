from django.urls import path
from .views import (ApplicationCreateView, MyApplicationsView, ApplicationDetailView,
                    WithdrawApplicationView, JobApplicationsView, UpdateApplicationStatusView,
                    ApplicationHistoryView)
urlpatterns = [
    path("applications/", ApplicationCreateView.as_view(), name="apply"),
    path("applications/my-applications/", MyApplicationsView.as_view(), name="my-applications"),
    path("applications/<int:pk>/", ApplicationDetailView.as_view(), name="application-detail"),
    path("applications/<int:pk>/withdraw/", WithdrawApplicationView.as_view(), name="withdraw-application"),
    path("jobs/<int:job_id>/applications/", JobApplicationsView.as_view(), name="job-applications"),
    path("applications/<int:pk>/status/", UpdateApplicationStatusView.as_view(), name="application-status"),
    path("applications/<int:pk>/history/", ApplicationHistoryView.as_view(), name="application-history"),
]
