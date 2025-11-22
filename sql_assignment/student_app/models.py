from django.db import models
from django.db.models import (
    CharField, EmailField, ForeignKey, SET_NULL
)

from base_folder.models import AbstractModel
from org_app.models import Org
from academics_app.models import Course


class Student(AbstractModel):
    org = ForeignKey(Org, on_delete=models.CASCADE)
    student_name = CharField(max_length=200)
    student_usn = CharField(max_length=50, unique=True)   # Roll No / USN
    email = EmailField(unique=True)
    gender = CharField(max_length=10, null=True, blank=True)
    course = ForeignKey(Course, on_delete=SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "CHA_Student"

    def __str__(self):
        return f"{self.student_name} - {self.student_usn}"
