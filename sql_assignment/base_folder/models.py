import json
import uuid

from django.db import models
from django.core import serializers
from simple_history.models import HistoricalRecords


class PrimaryAuditModel(models.Model):
    """Primary Key as uuid4."""
    uuid = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )

    class Meta:
        abstract = True

    def to_json(self, fields=None):
        data = json.loads(serializers.serialize("json", (self,)))[0]
        clean_data = {}
        if fields:
            for k, v in data.items():
                if k not in fields:
                    clean_data[k] = v
        else:
            clean_data = data.pop('fields')
        record_id = data.pop('pk')
        clean_data['id'] = record_id
        clean_data['uuid'] = record_id
        clean_data.pop('created_by', None)
        clean_data.pop('modified_by', None)
        return clean_data


class TimeAuditModel(models.Model):
    """Created and Modified times."""
    created_at = models.DateTimeField(verbose_name='Created At', auto_now_add=True)
    modified_at = models.DateTimeField(verbose_name='Modified At', auto_now=True)

    class Meta:
        abstract = True


class UserAuditModel(models.Model):
    """Creator and Modifier user account from admin."""

    # ✅ FIXED: use lazy model reference to avoid circular import
    created_by = models.ForeignKey(
        "accounts_app.Profile",  # instead of settings.AUTH_USER_MODEL
        related_name='created_%(class)s_set',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        verbose_name="Created By"
    )
    modified_by = models.ForeignKey(
        "accounts_app.Profile",  # instead of settings.AUTH_USER_MODEL
        related_name='updated_%(class)s_set',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        verbose_name="Modified By"
    )

    class Meta:
        abstract = True


class AbstractModel(PrimaryAuditModel, TimeAuditModel, UserAuditModel):
    history = HistoricalRecords(inherit=True)

    class Meta:
        abstract = True
        ordering = ['-created_at']
