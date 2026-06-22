from accounts.models import CustomerProfile


def get_staff_customers(user):

    return CustomerProfile.objects.filter(
        assigned_staff=user
    )