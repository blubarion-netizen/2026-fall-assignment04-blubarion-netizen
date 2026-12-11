from rest_framework.permissions import IsAuthenticated

class IsProjectManager(IsAuthenticated):
    """
    Custom permission to only allow project managers to access certain views.
    Assumes the User model has a 'is_project_manager' boolean field.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        # checks if the user has the role of project_manager
        if request.user.role == 'project_manager':
            return super().has_permission(request, view)
        return False