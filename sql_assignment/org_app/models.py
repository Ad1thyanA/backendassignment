from django.db import models
from django.db.models import (
    BooleanField,
    CharField,
    PositiveSmallIntegerField,
    UUIDField,
    TextField,
    DateTimeField
)

import uuid  # ✅ Add this — needed for default=uuid.uuid4

from base_folder.models import AbstractModel
from org_app.choices import OrgTypeChoices


class Org(AbstractModel):
    """
    The root model for the organization which defines the
    organization's basic details including contact details,
    T&C, logo(s). This model should have only one record.
    CHANAKYA currently does not support multi org model.
    """
    org_name = CharField(default='', max_length=50)
    global_org_code = CharField(null=True, max_length=50, unique=True)

    # ✅ Auto-generate UUID — no need to type manually anymore
    global_org_id = UUIDField(default=uuid.uuid4, unique=True, editable=False)

    is_active = models.BooleanField(default=True)
    social_media_logo = TextField(blank=True, null=True)
    t_and_c_content = TextField(blank=True, null=True)
    is_t_and_c_agreed = BooleanField(default=False)
    t_and_c_agreed_datetime = DateTimeField(blank=True, null=True)
    db_username = CharField(
        max_length=250, blank=True, null=True,
        help_text="Database user name at DB level")
    db_name = CharField(
        max_length=250, blank=True, null=True,
        help_text="Database Name at DB level")
    app_connect_db = CharField(
        max_length=250, blank=True, null=True,
        help_text="Database Name at App level")
    about_client = TextField(blank=True, null=True)
    org_type = PositiveSmallIntegerField(
        choices=OrgTypeChoices.choices(), blank=True, null=True,
        default=OrgTypeChoices.NOT_SELECTED.value)

    class Meta:
        db_table = "CHA_Org"

    def __str__(self):
        return self.org_name
