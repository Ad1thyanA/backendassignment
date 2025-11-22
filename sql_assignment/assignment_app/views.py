from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Assignment
from .serializers import AssignmentSerializer
from rest_framework.exceptions import PermissionDenied


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
       user = self.request.user
       if user.role != 'professor':
        raise PermissionDenied("Only professors can create assignments.")
       org = getattr(user, 'org', None)
       serializer.save(
            created_by=user,
            modified_by=user,
            org=org
        )

    def create(self, request, *args, **kwargs):
        if getattr(request.user, "role", None) != "professor":
            return Response({"error": "Access denied — only professors can create assignments."},
                            status=status.HTTP_403_FORBIDDEN)
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        if getattr(request.user, "role", None) != "professor":
            return Response({"error": "Access denied — only professors can update assignments."},
                            status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if getattr(request.user, "role", None) != "professor":
            return Response({"error": "Access denied — only professors can delete assignments."},
                            status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)
