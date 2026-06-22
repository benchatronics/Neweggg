from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from wallet.models import (
    Notification,
    Wallet,
    WithdrawalPIN,
)

User = get_user_model()


# =========================================================
# CREATE WALLET AUTOMATICALLY
# =========================================================

@receiver(post_save, sender=User)
def create_wallet(sender, instance, created, **kwargs):

    if created:

        Wallet.objects.create(
            user=instance
        )

        WithdrawalPIN.objects.create(
            user=instance
        )

        Notification.objects.create(
            user=instance,
            notification_type='system',
            title='Wallet Created',
            message='Your wallet was created successfully.'
        )