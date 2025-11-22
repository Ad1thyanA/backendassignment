from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import (
    BooleanField, CASCADE, CharField, DateField, DateTimeField,
    EmailField, ForeignKey, OneToOneField, UUIDField
)
# ❌ Remove this line:
# from org_app.models import Org

from base_folder.models import AbstractModel


class Profile(AbstractUser, AbstractModel):
    """
    Custom user model extending Django's AbstractUser.
    Includes organization link and auditing fields.
    Fully compatible with JWT authentication.
    """
    cognito_id = UUIDField(unique=True, blank=True, null=True)
    password = CharField(max_length=200, blank=True, null=True, default="")  # ✅ safe default
    username = CharField(max_length=150, unique=True, default="")  # ✅ safe default
    is_resigned = BooleanField(default=False)
    is_ad_created = BooleanField(default=False)
    inactive_from_date = DateField(blank=True, null=True)
    last_password_changed_date = DateTimeField(blank=True, null=True)

    # ✅ Use lazy string reference to break circular dependency
    org = ForeignKey("org_app.Org", on_delete=CASCADE, null=True, blank=True)

    # Define role for easy access (student/professor)
    role = CharField(
        max_length=50,
        choices=[("student", "Student"), ("professor", "Professor")],
        default="student"
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


class Professor(AbstractModel):
    """
    Detailed info about professors.
    Links to Profile for authentication.
    """
    profile = OneToOneField(Profile, on_delete=CASCADE)
    org = ForeignKey("org_app.Org", on_delete=CASCADE)  # ✅ also string reference

    first_name = CharField(blank=True, default='', max_length=300)
    last_name = CharField(blank=True, default='', max_length=300)
    primary_email = EmailField(max_length=300, unique=True)
    secondary_email = EmailField(null=True, blank=True, max_length=300)
    mobile_num = CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = "CHA_Professor"

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.primary_email}"
