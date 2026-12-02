from django.urls import path
from .views import CandidateRegisterView, RecruiterRegisterView, ProfileView
urlpatterns = [
    path("register/candidate/", CandidateRegisterView.as_view(), name="candidate-register"),
    path("register/recruiter/", RecruiterRegisterView.as_view(), name="recruiter-register"),
    path("profile/", ProfileView.as_view(), name="profile"),
]
