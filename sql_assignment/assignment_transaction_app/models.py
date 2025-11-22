from django.db import models
from django.db.models import (
    IntegerField, TextField, DateField, ForeignKey, SET_NULL
)

from base_folder.models import AbstractModel
from org_app.models import Org
from student_app.models import Student
from assignment_app.models import Assignment


class AssignmentTransaction(AbstractModel):
    org = ForeignKey(Org, on_delete=models.CASCADE)
    student = ForeignKey(Student, on_delete=SET_NULL, null=True, blank=True)
    assignment = ForeignKey(Assignment, on_delete=SET_NULL, null=True, blank=True)
    
    obtained_marks = IntegerField(null=True, blank=True)
    submit_date = DateField(null=True, blank=True)
    remarks = TextField(null=True, blank=True)

    class Meta:
        db_table = "CHA_Assignment_Transaction"

    def __str__(self):
        return f"{self.student} | {self.assignment}"
