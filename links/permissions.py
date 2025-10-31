from rest_framework import permissions

# Only owner or admin have permission
class IsOwnerOrAdmin(permissions.BasePermission):
    
    def has_permission(self, request, view):

        return bool(request.user and request.user.is_authenticated)
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_staff or request.user.is_superuser:
            return True

        if request.user == obj.owner:
            return True
        return False