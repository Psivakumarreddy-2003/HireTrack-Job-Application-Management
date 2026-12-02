from rest_framework.permissions import BasePermission, SAFE_METHODS
from accounts.models import User
class JobPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS: return True
        return bool(request.user.is_authenticated and request.user.role == User.RECRUITER)
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS: return True
        return obj.recruiter_id == request.user.id
