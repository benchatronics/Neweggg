# =========================================================
# wallet/views.py
# =========================================================

from wallet.utils import (
    convert_from_usd,
    convert_to_usd,
    get_fiat_rate,
    CURRENCY_SYMBOLS,
    CURRENCY_NAMES,
)

from wallet.models import FiatRate


from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)
from django.urls import reverse

from wallet.forms import (
    DepositForm,
    WithdrawalForm,
    SetWithdrawalPINForm,
)

from wallet.models import (
    CryptoWallet,
    Deposit,
    Withdrawal,
    WithdrawalPIN,
)

from wallet.services import (
    create_deposit,
    create_withdrawal,
)

from wallet.utils import (
    convert_to_usd,
)


from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import (
    Count,
    Sum,
)
from django.db.models.functions import TruncDate

from cart.models import Cart

from wallet.utils import (
    convert_from_usd,
    CURRENCY_SYMBOLS,
    CURRENCY_NAMES,
)


from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    render,
    get_object_or_404,
)

from wallet.models import Transaction
from wallet.utils import (
    convert_from_usd,
    CURRENCY_SYMBOLS,
    CURRENCY_NAMES,
)




@login_required
def payment_details_view(
    request,
    transaction_id,
):

    # ==========================================
    # CUSTOMER
    # ==========================================

    if (
        not request.user.is_staff
        and
        not request.user.is_superuser
    ):

        transaction = get_object_or_404(

            Transaction,

            id=transaction_id,

            user=request.user,

        )

    # ==========================================
    # STAFF / ADMIN
    # ==========================================

    else:

        transaction = get_object_or_404(

            Transaction,

            id=transaction_id,

        )

    # ==========================================
    # DISPLAY CURRENCY
    # ==========================================

    wallet = transaction.user.wallet

    display_currency = wallet.preferred_currency

    display_amount = convert_from_usd(

        transaction.amount_usd,

        display_currency,

    )

    context = {

        "active_tab": "wallet",

        "transaction": transaction,

        "display_currency": display_currency,

        "currency_name":

            CURRENCY_NAMES.get(

                display_currency,

                "US Dollar",

            ),

        "currency_symbol":

            CURRENCY_SYMBOLS.get(

                display_currency,

                "$",

            ),

        "display_amount": display_amount,

        "wallet": wallet,

    }

    return render(

        request,

        "wallet/payment_details.html",

        context,

    )


@login_required
def reports(request):

    wallet = request.user.wallet

    display_currency = wallet.preferred_currency

    # ==========================================
    # BASE QUERYSET
    # ==========================================

    # ==========================================
    # BASE QUERYSET
    # ==========================================

    if request.user.is_superuser:
        carts = Cart.objects.all()

    elif request.user.is_staff:
        carts = Cart.objects.filter(
            assigned_staff=request.user
            )
    else:
        carts = Cart.objects.filter(
            user=request.user
            )

    completed = carts.filter(
        status="completed"
    )

    pending = carts.filter(
        status__in=[
            "active",
            "staff_paid",
            "customer_notified",
            "waiting_approval",
            "customer_paid",
        ]
    )

    # ==========================================
    # SUMMARY
    # ==========================================

    total_sales_usd = (
        completed.aggregate(
            total=Sum("customer_total")
        )["total"]
        or Decimal("0.00")
    )

    total_profit_usd = (
        completed.aggregate(
            total=Sum("total_profit")
        )["total"]
        or Decimal("0.00")
    )

    pending_amount_usd = (
        pending.aggregate(
            total=Sum("customer_total")
        )["total"]
        or Decimal("0.00")
    )

    total_orders = completed.count()

    # ==========================================
    # DAILY REPORT
    # ==========================================

    reports = (

        completed

        .annotate(
            report_date=TruncDate(
                "created_at"
            )
        )

        .values(
            "report_date"
        )

        .annotate(

            orders=Count("id"),

            profit=Sum("total_profit"),

            sales=Sum("customer_total"),

        )

        .order_by(
            "-report_date"
        )

    )

    report_rows = []

    for row in reports:

        report_rows.append({

            "date": row["report_date"],

            "orders": row["orders"],

            "profit": convert_from_usd(
                row["profit"] or Decimal("0"),
                display_currency,
            ),

            "sales": convert_from_usd(
                row["sales"] or Decimal("0"),
                display_currency,
            ),

        })

    context = {

        "active_tab": "wallet",

        "currency_symbol":
        CURRENCY_SYMBOLS.get(
            display_currency,
            "$",
        ),

        "currency_name":
        CURRENCY_NAMES.get(
            display_currency,
            "US Dollar",
        ),

        "display_currency":
        display_currency,

        "total_sales":
        convert_from_usd(
            total_sales_usd,
            display_currency,
        ),

        "pending_amount":
        convert_from_usd(
            pending_amount_usd,
            display_currency,
        ),

        "total_profit":
        convert_from_usd(
            total_profit_usd,
            display_currency,
        ),

        "total_orders":
        total_orders,

        "reports":
        report_rows,

    }

    return render(
        request,
        "wallet/reports.html",
        context,
    )


# =========================================================
# WALLET DASHBOARD
# =========================================================
@login_required
def wallet_dashboard(request):

    wallet = request.user.wallet

    transactions = (
        request.user.transactions
        .all()
        .select_related()
        [:20]
    )

    display_currency = wallet.preferred_currency

    display_balance = convert_from_usd(
        wallet.available_balance,
        display_currency
    )

    return render(
        request,
        "wallet/wallet_overview.html",
        {
            "wallet": wallet,
            "transactions": transactions,
            "active_tab": "wallet",

            "display_currency": display_currency,
            "display_balance": display_balance,

            "currency_symbol": CURRENCY_SYMBOLS.get(
                display_currency,
                "$"
            ),

            "currency_name": CURRENCY_NAMES.get(
                display_currency,
                "US Dollar"
            ),
        }
    )

@login_required
def update_currency(request):

    if request.method == "POST":

        currency = request.POST.get("currency")

        if currency in ["USD", "EUR", "GBP"]:

            request.user.wallet.preferred_currency = currency
            request.user.wallet.save(
                update_fields=["preferred_currency"]
            )

    return redirect("wallet:dashboard")

"""
@login_required
def wallet_dashboard(request):

    wallet = request.user.wallet

    transactions = (
        request.user.transactions
        .all()
        .select_related()
        [:20]
    )

    # =====================================
    # DISPLAY CURRENCY
    # =====================================

    display_currency = request.session.get(
        "display_currency",
        "USD"
    )

    usd_balance = wallet.balance_usd

    if display_currency == "EUR":

        display_balance = usd_balance * 0.92
        currency_symbol = "€"
        currency_name = "Euro"

    elif display_currency == "GBP":

        display_balance = usd_balance * 0.79
        currency_symbol = "£"
        currency_name = "British Pound"

    else:

        display_currency = "USD"
        display_balance = usd_balance
        currency_symbol = "$"
        currency_name = "US Dollar"

    return render(
        request,
        "wallet/wallet_overview.html",
        {
            "wallet": wallet,
            "transactions": transactions,

            # active nav
            "active_tab": "wallet",

            # currency display
            "display_currency": display_currency,
            "display_balance": display_balance,
            "currency_symbol": currency_symbol,
            "currency_name": currency_name,
        }
    )
"""
# =========================================================
# CREATE DEPOSIT
# =========================================================

@login_required
def create_deposit_view(request):

    wallets = CryptoWallet.objects.filter(
        is_active=True
    )

    if request.method == 'POST':

        form = DepositForm(request.POST)

        if form.is_valid():

            try:

                # =====================================
                # FORM DATA
                # =====================================

                amount = form.cleaned_data[
                    'amount'
                ]

                crypto_type = form.cleaned_data[
                    'crypto_type'
                ]

                display_currency = form.cleaned_data[
                    'display_currency'
                ]

                # =====================================
                # CONVERT TO USD
                # =====================================

                usd_amount = convert_to_usd(

                    amount,

                    display_currency

                )

                # =====================================
                # CURRENCY SYMBOL
                # =====================================

                currency_symbol = request.POST.get(
                    'currency_symbol',
                    '$'
                )

                # =====================================
                # ACTIVE WALLET
                # =====================================

                crypto_wallet = (
                    wallets.filter(
                        crypto=crypto_type
                    ).first()
                )

                if not crypto_wallet:

                    messages.error(
                        request,
                        'Payment wallet unavailable.'
                    )

                    return redirect(
                        'wallet:deposit'
                    )

                # =====================================
                # CREATE DEPOSIT
                # =====================================

                deposit = create_deposit(

                    user=request.user,

                    # USER DISPLAY AMOUNT
                    display_amount=amount,

                    # INTERNAL USD LEDGER
                    amount_usd=usd_amount,

                    crypto_type=crypto_type,

                    wallet_address=crypto_wallet.wallet_address,

                    display_currency=display_currency,
                )

                if not deposit:

                    messages.error(
                        request,
                        'Unable to create deposit.'
                    )

                    return redirect(
                        'wallet:deposit'
                    )

                messages.success(
                    request,
                    'Deposit created successfully.'
                )

                # =====================================
                # PAYMENT PAGE
                # =====================================

                return redirect(
                    f"{reverse('wallet:deposit_payment', args=[deposit.id])}"
                    f"?currency_symbol={currency_symbol}"
                )

            except Exception as error:

                print(
                    'DEPOSIT ERROR:',
                    str(error)
                )

                messages.error(
                    request,
                    str(error)
                )

        else:

            print(form.errors)

            messages.error(
                request,
                'Invalid deposit form.'
            )

    else:

        form = DepositForm()


    return render(
    request,
    'wallet/wallet_deposit.html',
    {
        'form': form,
        'wallets': wallets,

        'usd_balance': request.user.wallet.available_balance,

        'eur_rate': get_fiat_rate('EUR'),

        'gbp_rate': get_fiat_rate('GBP'),
    }
)

# =========================================================
# DEPOSIT PAYMENT PAGE
# =========================================================

@login_required
def deposit_payment_view(
    request,
    deposit_id
):

    deposit = get_object_or_404(

        Deposit.objects.select_related(
            'transaction',
            'deposit_wallet',
        ),

        id=deposit_id,

        user=request.user,
    )

    transaction = deposit.transaction

    # =========================================
    # CURRENCY SYMBOL
    # =========================================

    currency_symbol = request.GET.get(
        'currency_symbol',
        '$'
    )

    return render(
        request,
        'wallet/wallet_deposit_payment.html',
        {
            'deposit': deposit,

            'transaction': transaction,

            'wallet_address':
                transaction.wallet_address,

            'crypto_amount':
                transaction.crypto_amount,

            'crypto_type':
                transaction.crypto_type,

            'currency_symbol':
                currency_symbol,
        }
    )


# =========================================================
# VERIFY PAYMENT PAGE
# =========================================================

@login_required
def deposit_verification_view(
    request,
    deposit_id
):

    deposit = get_object_or_404(

        Deposit.objects.select_related(
            'transaction',
            'deposit_wallet',
        ),

        id=deposit_id,

        user=request.user,
    )

    messages.success(
        request,
        'Payment submitted successfully.'
    )

    return render(
        request,
        'wallet/wallet_deposit_verification.html',
        {
            'deposit': deposit,
            'transaction': deposit.transaction,
        }
    )


# =========================================================
# CREATE WITHDRAWAL
# =========================================================

@login_required
def create_withdrawal_view(request):

    # =====================================================
    # CHECK WITHDRAWAL PIN
    # =====================================================

    if (
        not hasattr(request.user, 'withdrawal_pin')
        or
        not request.user.withdrawal_pin.pin_hash
    ):

        messages.info(
            request,
            'Please set your withdrawal PIN first.'
        )

        return redirect(
            f"{reverse('wallet:set_withdrawal_pin')}?"
            f"next={reverse('wallet:withdrawal')}"
        )

    # =====================================================
    # HANDLE FORM
    # =====================================================

    if request.method == 'POST':

        form = WithdrawalForm(request.POST)

        if form.is_valid():

            try:

                # =====================================
                # DISPLAY CURRENCY
                # =====================================

                display_currency = form.cleaned_data[
                    'display_currency'
                ]

                # =====================================
                # CONVERT TO USD
                # =====================================

                usd_amount = convert_to_usd(

                    form.cleaned_data['amount'],

                    display_currency

                )

                # =====================================
                # CREATE WITHDRAWAL
                # =====================================

                withdrawal = create_withdrawal(

                    user=request.user,

                    # ORIGINAL USER AMOUNT
                    display_amount=form.cleaned_data[
                        'amount'
                    ],

                    # INTERNAL USD AMOUNT
                    amount_usd=usd_amount,

                    crypto_type=form.cleaned_data[
                        'crypto_type'
                    ],

                    wallet_address=form.cleaned_data[
                        'wallet_address'
                    ],

                    pin=form.cleaned_data[
                        'pin'
                    ],

                    display_currency=display_currency,
                )

                messages.success(
                    request,
                    'Withdrawal request submitted successfully.'
                )

                return redirect(
                    'wallet:withdrawal_success',
                    withdrawal_id=withdrawal.id
                )

            except Exception as error:

                print(
                    'WITHDRAW ERROR:',
                    str(error)
                )

                messages.error(
                    request,
                    str(error)
                )

        else:

            print(form.errors)

            messages.error(
                request,
                'Invalid withdrawal form.'
            )

    else:

        form = WithdrawalForm()

    # =====================================================
    # RENDER PAGE
    # =====================================================

    return render(
    request,
    'wallet/wallet_withdraw.html',
    {
        'form': form,
        'wallet': request.user.wallet,

        'usd_balance': request.user.wallet.available_balance,

        'eur_rate': get_fiat_rate('EUR'),
        'gbp_rate': get_fiat_rate('GBP'),
    }
)

# =========================================================
# SET WITHDRAWAL PIN
# =========================================================
"""
@login_required
def set_withdrawal_pin_view(request):

    if request.method == 'POST':

        form = SetWithdrawalPINForm(
            request.POST
        )

        if form.is_valid():

            pin = form.cleaned_data['pin']

            withdrawal_pin, created = (
                WithdrawalPIN.objects.get_or_create(
                    user=request.user
                )
            )

            withdrawal_pin.set_pin(pin)

            withdrawal_pin.is_locked = False

            withdrawal_pin.failed_attempts = 0

            withdrawal_pin.save()

            messages.success(
                request,
                'Withdrawal PIN set successfully.'
            )

            next_url = (
                request.GET.get('next')
                or
                request.POST.get('next')
                or
                reverse('wallet:withdrawal')
            )

            return redirect(next_url)

    else:

        form = SetWithdrawalPINForm()
    next_url = (request.GET.get('next')
    or
    request.POST.get('next')
    )
    if next_url and 'accounts:settings' in next_url:
        messages.error(request,form.errors.as_text())
        return redirect(next_url)
    return render(request, 'wallet/set_withdrawal_pin.html',{
        'form': form
        }
        )
"""
@login_required
def set_withdrawal_pin_view(request):

    if request.method == "POST":

        form = SetWithdrawalPINForm(
            request.POST
        )

        if form.is_valid():

            pin = form.cleaned_data["pin"]

            withdrawal_pin, created = (
                WithdrawalPIN.objects.get_or_create(
                    user=request.user
                )
            )

            withdrawal_pin.set_pin(pin)

            withdrawal_pin.is_locked = False

            withdrawal_pin.failed_attempts = 0

            withdrawal_pin.save()

            messages.success(
                request,
                "Withdrawal PIN set successfully."
            )

            next_url = (
                request.POST.get("next")
                or
                reverse("wallet:withdrawal")
            )

            return redirect(next_url)

        # =====================================
        # INVALID FORM
        # =====================================

        next_url = (
            request.POST.get("next")
            or ""
        )

        if "settings/pin" in next_url:

            withdrawal_pin = getattr(
                request.user,
                "withdrawal_pin",
                None
            )

            return render(
                request,
                "accounts/mobile_pin_settings.html",
                {
                    "form": form,
                    "withdrawal_pin": withdrawal_pin,
                    "has_pin": (
                        withdrawal_pin is not None
                    ),
                }
            )

    else:

        form = SetWithdrawalPINForm()


    return render( request, "wallet/set_withdrawal_pin.html", { "form": form,
    "next": request.GET.get("next", ""),
    }
    )

# =========================================================
# WITHDRAWAL SUCCESS
# =========================================================

@login_required
def withdrawal_success_view(
    request,
    withdrawal_id
):

    withdrawal = get_object_or_404(
        Withdrawal.objects.select_related(
            'transaction',
            'user__wallet'
        ),
        id=withdrawal_id,
        user=request.user
    )

    transaction = withdrawal.transaction

    # =====================================================
    # CRYPTO COLORS
    # =====================================================

    crypto_colors = {
        'BTC': '#F7931A',
        'ETH': '#627EEA',
        'USDT': '#26A17B',
    }

    crypto_color = crypto_colors.get(
        transaction.crypto_type,
        '#F7931A'
    )

    # =====================================================
    # SHORT ADDRESS
    # =====================================================

    wallet_address = (
        transaction.wallet_address
    )

    short_address = (
        f"{wallet_address[:6]}..."
        f"{wallet_address[-4:]}"
    )

    return render(
        request,
        'wallet/wallet_withdraw_success.html',
        {
            'withdrawal': withdrawal,
            'transaction': transaction,
            'crypto_color': crypto_color,
            'short_address': short_address,
        }
    )