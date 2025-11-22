from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        # Since Profile *is* the user, we no longer create another Profile object.
        # But we can set defaults like role if missing.
        if not instance.role:
            instance.role = "student"
            instance.save()


