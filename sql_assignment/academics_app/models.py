from django.db import models
from django.db.models import (
    CharField, PositiveSmallIntegerField, ForeignKey, SET_NULL, CASCADE
)

from base_folder.models import AbstractModel
from org_app.models import Org


class Course(AbstractModel):
    org = ForeignKey(Org, on_delete=CASCADE)
    course_name = CharField(max_length=300)
    course_code = CharField(unique=True, max_length=20)

    class Meta:
        db_table = "CHA_Course"

    def __str__(self):
        return f"{self.course_name} - {self.course_code}"


class Semester(AbstractModel):
    org = ForeignKey(Org, on_delete=CASCADE)
    sem_name = PositiveSmallIntegerField()
    sem_code = CharField(unique=True, max_length=20)
    course = ForeignKey(Course, on_delete=SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "CHA_Semester"

    def __str__(self):
        return f"{self.sem_name} ({self.sem_code})"


class Subject(AbstractModel):
    org = ForeignKey(Org, on_delete=CASCADE)
    sub_name = CharField(max_length=300)
    sub_code = CharField(unique=True, max_length=50)
    semester = ForeignKey(Semester, on_delete=SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "CHA_Subject"

    def __str__(self):
        return f"{self.sub_name} ({self.sub_code})"


class TechSkill(AbstractModel):
    org = ForeignKey(Org, on_delete=CASCADE)
    skill_name = CharField(max_length=300)
    skill_code = CharField(unique=True, max_length=50)
    subject = ForeignKey(Subject, on_delete=SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "CHA_TechSkill"

    def __str__(self):
        return f"{self.skill_name} ({self.skill_code})"
