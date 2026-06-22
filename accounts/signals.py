from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

from accounts.models import CustomerProfile

User = get_user_model()


@receiver(post_save, sender=User)
def create_customer_profile(sender, instance, created, **kwargs):

    if created:

        CustomerProfile.objects.create(
            user=instance,
            legal_name=instance.username,
            country_code="+1",
            nationality="US",
            gender="other",
        )