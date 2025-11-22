from django.db import models
from django.db.models import (
    CharField, TextField, IntegerField, DateField,
    ForeignKey, SET_NULL
)

from base_folder.models import AbstractModel
from org_app.models import Org
from academics_app.models import Course, Semester, Subject, TechSkill


class Assignment(AbstractModel):
    org = ForeignKey(Org, on_delete=models.CASCADE)
    assignment_name = CharField(max_length=300)
    assignment_description = TextField(max_length=500)
    start_date = DateField()
    end_date = DateField()
    total_marks = IntegerField()
    assignment_code = CharField(max_length=30, unique=True)

    course = ForeignKey(Course, on_delete=SET_NULL, null=True, blank=True)
    semester = ForeignKey(Semester, on_delete=SET_NULL, null=True, blank=True)
    subject = ForeignKey(Subject, on_delete=SET_NULL, null=True, blank=True)
    tech_skill = ForeignKey(TechSkill, on_delete=SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "CHA_Assignment"

    def __str__(self):
        return f"{self.assignment_name} ({self.assignment_code})"

