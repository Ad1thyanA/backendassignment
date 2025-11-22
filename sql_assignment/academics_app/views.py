# academics_app/views.py
from rest_framework import viewsets
from .models import Course, Semester, Subject, TechSkill
from .serializers import (
    CourseSerializer, SemesterSerializer, SubjectSerializer, TechSkillSerializer
)
from .permissions import IsProfessorOrAdminOrReadOnly


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsProfessorOrAdminOrReadOnly]


class SemesterViewSet(viewsets.ModelViewSet):
    queryset = Semester.objects.all()
    serializer_class = SemesterSerializer
    permission_classes = [IsProfessorOrAdminOrReadOnly]


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsProfessorOrAdminOrReadOnly]


class TechSkillViewSet(viewsets.ModelViewSet):
    queryset = TechSkill.objects.all()
    serializer_class = TechSkillSerializer
    permission_classes = [IsProfessorOrAdminOrReadOnly]

