from django.contrib import admin
from .models import JobApplication, ApplicationHistory
admin.site.register(JobApplication)
admin.site.register(ApplicationHistory)
