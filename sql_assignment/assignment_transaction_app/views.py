from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import AssignmentTransaction
from .serializers import AssignmentTransactionSerializer

class AssignmentTransactionViewSet(viewsets.ModelViewSet):
    queryset = AssignmentTransaction.objects.all()
    serializer_class = AssignmentTransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        """Allow only students to submit assignments"""
        user = request.user

        # ✅ Allow only students
        if getattr(user, "role", None) != "student":
            return Response(
                {"error": "Access denied — only students can submit assignments."},
                status=status.HTTP_403_FORBIDDEN
            )

        # ✅ Attach org automatically if needed
        data = request.data.copy()
        if "org" not in data and hasattr(user, "org_id"):
            data["org"] = str(user.org_id)

        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            submission = serializer.save()
            return Response(
                self.get_serializer(submission).data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
