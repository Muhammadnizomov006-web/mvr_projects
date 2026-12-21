from rest_framework.permissions import BasePermission,SAFE_METHODS
from django.contrib.auth import get_user_model




User = get_user_model()
class SuperUserOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        u=request.user
        return bool(u and u.is_authenticated and u.is_superuser and u.is_active)



class UsersOnly(BasePermission):
    def has_permission(self, request, view):
        if not User.objects.exists():
            return True
        u=request.user
        return bool(u and u.is_authenticated and u.is_superuser and u.is_active)











class IsSuperUser(BasePermission):
    def has_permission(self, request, view):
        u = request.user
        return bool(u and u.is_authenticated and u.is_superuser and u.is_active)

    