from wallet.models import (
    Transaction,
)


# =========================================================
# USER TRANSACTIONS
# =========================================================

def get_user_transactions(user):

    return Transaction.objects.filter(
        user=user
    )


# =========================================================
# USER DEPOSITS
# =========================================================

def get_user_deposits(user):

    return user.deposits.select_related(
        'transaction'
    )


# =========================================================
# USER WITHDRAWALS
# =========================================================

def get_user_withdrawals(user):

    return user.withdrawals.select_related(
        'transaction'
    )