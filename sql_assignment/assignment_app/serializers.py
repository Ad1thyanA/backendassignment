from rest_framework import serializers
from accounts_app.models import Profile
from org_app.models import Org
from .models import Assignment
from academics_app.models import Course, Semester, Subject, TechSkill


class AssignmentSerializer(serializers.ModelSerializer):
    org = serializers.SlugRelatedField(
        slug_field='global_org_code',   # or 'global_org_id' if you want UUID
        queryset=Org.objects.all(),
        required=False
    )
    created_by = serializers.SlugRelatedField(
        slug_field='username', read_only=True
    )
    modified_by = serializers.SlugRelatedField(
        slug_field='username', read_only=True
    )
    course = serializers.SlugRelatedField(
        slug_field='course_code',
        queryset=Course.objects.all(),
        required=False
    )
    semester = serializers.SlugRelatedField(
        slug_field='sem_code',
        queryset=Semester.objects.all(),
        required=False
    )
    subject = serializers.SlugRelatedField(
        slug_field='sub_name',
        queryset=Subject.objects.all(),
        required=False
    )
    tech_skill = serializers.SlugRelatedField(
        slug_field='skill_name',
        queryset=TechSkill.objects.all(),
        required=False
    )

    class Meta:
        model = Assignment
        fields = '__all__'
