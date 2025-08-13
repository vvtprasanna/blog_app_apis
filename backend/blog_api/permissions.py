from rest_framework import permissions

class IsAuthorOrAdminOrReadOnly(permissions.BasePermission):
    """
    Only author or admin can edit/delete.
    Others can only read.
    """
    def has_object_permission(self, request, view, obj):
       
        return obj.author == request.user or request.user.is_staff
