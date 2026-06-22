from django.shortcuts import render


def wallet_view(request):
    return render(request, "wallet/wallet_overview.html")

def wallet_deposit(request):
    return render(request, "wallet/wallet_deposit.html")


def payment_details(request):
    return render(request, "wallet/payment_details.html")

def wallet_withdrawal(request):
    return render(request, "wallet/wallet_withdraw.html")

def withdrawal_pin(request):
    return render(request, "wallet/withdrawal_pin.html")


def withdrawal_success(request):
    return render(request, "wallet/withdrawal_success.html")