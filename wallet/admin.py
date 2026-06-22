# =========================================================
# wallet/admin.py
# =========================================================

from django.contrib import admin, messages
from django.db.models import Sum
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html
from django.utils import timezone

from wallet.models import (
    AuditLog,
    CryptoWallet,
    Deposit,
    ExchangeRate,
    Notification,
    Receipt,
    Transaction,
    Wallet,
    Withdrawal,
    WithdrawalPIN,
)

from wallet.models import FiatRate


@admin.register(FiatRate)
class FiatRateAdmin(admin.ModelAdmin):

    list_display = (
        'currency',
        'usd_rate',
        'updated_at',
    )



# =========================================================
# WALLET ADMIN
# =========================================================

@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'balance_usd',
        'locked_balance_usd',
        'available_balance_display',
        'total_deposited',
        'total_withdrawn',
        'is_active',
        'created_at',
    )

    search_fields = (
        'user__email',
        'user__username',
    )

    list_filter = (
        'is_active',
        'created_at',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
        'available_balance_display',
    )

    ordering = ('-created_at',)

    @admin.display(description='Available Balance')
    def available_balance_display(self, obj):

        return obj.available_balance


# =========================================================
# WITHDRAWAL PIN ADMIN
# =========================================================

@admin.register(WithdrawalPIN)
class WithdrawalPINAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'failed_attempts',
        'is_locked',
        'last_attempt_at',
        'created_at',
    )

    search_fields = (
        'user__email',
        'user__username',
    )

    list_filter = (
        'is_locked',
        'created_at',
    )

    readonly_fields = (
        'pin_hash',
        'created_at',
        'updated_at',
    )


# =========================================================
# CRYPTO WALLET ADMIN
# =========================================================

@admin.register(CryptoWallet)
class CryptoWalletAdmin(admin.ModelAdmin):

    list_display = (
        'crypto',
        'network',
        'wallet_address',
        'minimum_deposit',
        'minimum_withdrawal',
        'is_active',
        'created_at',
    )

    search_fields = (
        'wallet_address',
    )

    list_filter = (
        'crypto',
        'network',
        'is_active',
    )

    readonly_fields = (
        'created_at',
    )


# =========================================================
# TRANSACTION ADMIN
# =========================================================

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):

    list_display = (
        'short_id',
        'user',
        'transaction_type',
        'crypto_type',
        'amount_usd',
        'crypto_amount',
        'status_badge',
        'created_at',
    )

    search_fields = (
        'id',
        'txid',
        'wallet_address',
        'user__email',
        'user__username',
    )

    list_filter = (
        'transaction_type',
        'status',
        'crypto_type',
        'display_currency',
        'created_at',
    )

    readonly_fields = (
        'id',
        'created_at',
        'updated_at',
        'completed_at',
    )

    ordering = ('-created_at',)

    fieldsets = (

        (
            'Transaction Information',
            {
                'fields': (
                    'id',
                    'user',
                    'transaction_type',
                    'status',
                )
            },
        ),

        (
            'Financial Information',
            {
                'fields': (
                    'crypto_type',
                    'display_currency',
                    'amount_usd',
                    'crypto_amount',
                    'exchange_rate',
                )
            },
        ),

        (
            'Blockchain Information',
            {
                'fields': (
                    'wallet_address',
                    'txid',
                    'blockchain_confirmations',
                )
            },
        ),

        (
            'Additional Information',
            {
                'fields': (
                    'note',
                    'admin_note',
                    'ip_address',
                    'device_info',
                )
            },
        ),

        (
            'Timestamps',
            {
                'fields': (
                    'created_at',
                    'updated_at',
                    'completed_at',
                )
            },
        ),

    )

    @admin.display(description='Transaction ID')
    def short_id(self, obj):

        return str(obj.id)[:10]

    @admin.display(description='Status')
    def status_badge(self, obj):

        colors = {
            'pending': '#f59e0b',
            'processing': '#3b82f6',
            'approved': '#8b5cf6',
            'completed': '#22c55e',
            'sent': '#22c55e',
            'failed': '#ef4444',
            'rejected': '#dc2626',
        }

        color = colors.get(obj.status, '#6b7280')

        return format_html(
            '''
            <span style="
                background:{};
                color:white;
                padding:4px 10px;
                border-radius:20px;
                font-size:12px;
                font-weight:600;
            ">
                {}
            </span>
            ''',
            color,
            obj.status.upper(),
        )


# =========================================================
# DEPOSIT ADMIN
# =========================================================

@admin.register(Deposit)
class DepositAdmin(admin.ModelAdmin):

    list_display = (
        'transaction_id',
        'user',
        'crypto_type',
        'amount',
        'is_confirmed',
        'confirmed_at',
        'approve_button',
        'created_at',
    )

    search_fields = (
        'transaction__id',
        'user__email',
        'user__username',
    )

    # =====================================================
    # FIXED
    # =====================================================

    list_filter = (
        'is_confirmed',
        'transaction__crypto_type',
    )

    # =====================================================
    # FIXED
    # =====================================================

    readonly_fields = (
        'confirmed_at',
    )

    # =====================================================
    # OPTIONAL BUT RECOMMENDED
    # =====================================================

    ordering = (
        '-transaction__created_at',
    )

    actions = [
        'confirm_selected_deposits'
    ]

    # =====================================================
    # DISPLAY METHODS
    # =====================================================

    @admin.display(description='Transaction')
    def transaction_id(self, obj):

        return str(obj.transaction.id)[:10]

    @admin.display(description='Crypto')
    def crypto_type(self, obj):

        return obj.transaction.crypto_type

    @admin.display(description='Amount')
    def amount(self, obj):

        return obj.transaction.amount_usd

    @admin.display(description='Created')
    def created_at(self, obj):

        return obj.transaction.created_at

    # =====================================================
    # APPROVE BUTTON
    # =====================================================

    @admin.display(description='Approve')
    def approve_button(self, obj):

        if obj.is_confirmed:
            return "Confirmed"

        url = reverse(
            'admin:confirm_deposit',
            args=[obj.pk]
        )

        return format_html(
            '<a class="button" href="{}">Approve</a>',
            url,
        )

    # =====================================================
    # CUSTOM URLS
    # =====================================================

    def get_urls(self):

        from django.urls import path

        urls = super().get_urls()

        custom_urls = [

            path(
                '<int:deposit_id>/confirm/',
                self.admin_site.admin_view(
                    self.confirm_deposit_view
                ),
                name='confirm_deposit',
            ),

        ]

        return custom_urls + urls

    # =====================================================
    # SINGLE APPROVAL
    # =====================================================

    def confirm_deposit_view(
        self,
        request,
        deposit_id
    ):

        deposit = self.get_object(
            request,
            deposit_id
        )

        if deposit and not deposit.is_confirmed:

            deposit.confirmed_by = request.user

            deposit.confirm_deposit()

            messages.success(
                request,
                'Deposit approved successfully.'
            )

        return redirect(
            'admin:wallet_deposit_changelist'
        )

    # =====================================================
    # BULK APPROVAL
    # =====================================================

    def confirm_selected_deposits(
        self,
        request,
        queryset
    ):

        approved_count = 0

        for deposit in queryset:

            if not deposit.is_confirmed:

                deposit.confirmed_by = request.user

                deposit.confirm_deposit()

                approved_count += 1

        self.message_user(
            request,
            f'{approved_count} deposits approved successfully.'
        )

    confirm_selected_deposits.short_description = (
        'Approve selected deposits'
    )


# =========================================================
# WITHDRAWAL ADMIN
# =========================================================

@admin.register(Withdrawal)
class WithdrawalAdmin(admin.ModelAdmin):

    list_display = (
        'transaction_id',
        'user',
        'crypto_type',
        'amount',
        'transaction_status',
        'approved',
        'rejected',
        'sent',
        'approve_action',
        'reject_action',
        'mark_sent_action',
        'created_at',
    )

    search_fields = (
        'transaction__id',
        'transaction__txid',
        'tx_hash',
        'user__email',
        'user__username',
    )

    list_filter = (
        'approved',
        'rejected',
        'sent',
        'transaction__status',
        'transaction__crypto_type',
        'transaction__created_at',
    )

    readonly_fields = (
        'approved_at',
        'sent_at',
    )

    ordering = (
        '-transaction__created_at',
    )

    # =====================================================
    # AUTO FIX ADMIN CHECKBOX STATES
    # =====================================================

    def save_model(
        self,
        request,
        obj,
        form,
        change
    ):

        # =========================================
        # REJECTED
        # =========================================

        if obj.rejected:

            obj.approved = False
            obj.sent = False

            obj.transaction.status = 'rejected'

        # =========================================
        # SENT
        # =========================================

        elif obj.sent:

            obj.approved = True
            obj.rejected = False

            obj.transaction.status = 'completed'

        # =========================================
        # APPROVED
        # =========================================

        elif obj.approved:

            obj.rejected = False

            obj.transaction.status = 'approved'

        # =========================================
        # DEFAULT
        # =========================================

        else:

            obj.transaction.status = 'pending'

        obj.transaction.save()

        super().save_model(
            request,
            obj,
            form,
            change
        )

    # =====================================================
    # DISPLAY FIELDS
    # =====================================================

    @admin.display(description='Transaction')
    def transaction_id(self, obj):

        return str(obj.transaction.id)[:10]

    @admin.display(description='Crypto')
    def crypto_type(self, obj):

        return obj.transaction.crypto_type

    @admin.display(description='Amount')
    def amount(self, obj):

        return obj.transaction.amount_usd

    @admin.display(description='Status')
    def transaction_status(self, obj):

        return obj.transaction.status

    @admin.display(description='Created')
    def created_at(self, obj):

        return obj.transaction.created_at

    # =====================================================
    # APPROVE BUTTON
    # =====================================================

    @admin.display(description='Approve')
    def approve_action(self, obj):

        if obj.approved:
            return "Approved"

        if obj.rejected:
            return "Rejected"

        if obj.sent:
            return "Completed"

        url = reverse(
            'admin:approve_withdrawal',
            args=[obj.pk]
        )

        return format_html(
            '<a class="button" '
            'style="background:#28a745;color:white;'
            'padding:6px 12px;border-radius:6px;" '
            'href="{}">Approve</a>',
            url,
        )

    # =====================================================
    # REJECT BUTTON
    # =====================================================

    @admin.display(description='Reject')
    def reject_action(self, obj):

        if obj.rejected:
            return "Rejected"

        if obj.sent:
            return "Completed"

        url = reverse(
            'admin:reject_withdrawal',
            args=[obj.pk]
        )

        return format_html(
            '<a class="button" '
            'style="background:#dc3545;color:white;'
            'padding:6px 12px;border-radius:6px;" '
            'href="{}">Reject</a>',
            url,
        )

    # =====================================================
    # COMPLETE BUTTON
    # =====================================================

    @admin.display(description='Complete')
    def mark_sent_action(self, obj):

        if obj.sent:
            return "Completed"

        if not obj.approved:
            return "Approve First"

        if obj.rejected:
            return "Rejected"

        url = reverse(
            'admin:mark_withdrawal_sent',
            args=[obj.pk]
        )

        return format_html(
            '<a class="button" '
            'style="background:#007bff;color:white;'
            'padding:6px 12px;border-radius:6px;" '
            'href="{}">Complete</a>',
            url,
        )

    # =====================================================
    # CUSTOM URLS
    # =====================================================

    def get_urls(self):

        from django.urls import path

        urls = super().get_urls()

        custom_urls = [

            path(
                '<int:withdrawal_id>/approve/',
                self.admin_site.admin_view(
                    self.approve_withdrawal_view
                ),
                name='approve_withdrawal',
            ),

            path(
                '<int:withdrawal_id>/reject/',
                self.admin_site.admin_view(
                    self.reject_withdrawal_view
                ),
                name='reject_withdrawal',
            ),

            path(
                '<int:withdrawal_id>/mark-sent/',
                self.admin_site.admin_view(
                    self.mark_sent_view
                ),
                name='mark_withdrawal_sent',
            ),

        ]

        return custom_urls + urls

    # =====================================================
    # APPROVE VIEW
    # =====================================================

    def approve_withdrawal_view(
        self,
        request,
        withdrawal_id
    ):

        withdrawal = self.get_object(
            request,
            withdrawal_id
        )

        if not withdrawal:

            messages.error(
                request,
                'Withdrawal not found.'
            )

            return redirect(
                'admin:wallet_withdrawal_changelist'
            )

        try:

            withdrawal.approve_withdrawal(
                admin_user=request.user
            )

            messages.success(
                request,
                'Withdrawal approved successfully.'
            )

        except Exception as error:

            messages.error(
                request,
                str(error)
            )

        return redirect(
            'admin:wallet_withdrawal_changelist'
        )

    # =====================================================
    # REJECT VIEW
    # =====================================================

    def reject_withdrawal_view(
        self,
        request,
        withdrawal_id
    ):

        withdrawal = self.get_object(
            request,
            withdrawal_id
        )

        if not withdrawal:

            messages.error(
                request,
                'Withdrawal not found.'
            )

            return redirect(
                'admin:wallet_withdrawal_changelist'
            )

        try:

            withdrawal.reject_withdrawal(
                reason='Rejected by admin',
                admin_user=request.user
            )

            messages.success(
                request,
                'Withdrawal rejected successfully.'
            )

        except Exception as error:

            messages.error(
                request,
                str(error)
            )

        return redirect(
            'admin:wallet_withdrawal_changelist'
        )

    # =====================================================
    # COMPLETE VIEW
    # =====================================================

    def mark_sent_view(
        self,
        request,
        withdrawal_id
    ):

        withdrawal = self.get_object(
            request,
            withdrawal_id
        )

        if not withdrawal:

            messages.error(
                request,
                'Withdrawal not found.'
            )

            return redirect(
                'admin:wallet_withdrawal_changelist'
            )

        try:

            withdrawal.complete_withdrawal()

            messages.success(
                request,
                'Withdrawal completed successfully.'
            )

        except Exception as error:

            messages.error(
                request,
                str(error)
            )

        return redirect(
            'admin:wallet_withdrawal_changelist'
        )

# =========================================================
# NOTIFICATION ADMIN
# =========================================================

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'notification_type',
        'title',
        'is_read',
        'created_at',
    )

    search_fields = (
        'title',
        'message',
        'user__email',
    )

    list_filter = (
        'notification_type',
        'is_read',
        'created_at',
    )

    readonly_fields = (
        'created_at',
    )


# =========================================================
# AUDIT LOG ADMIN
# =========================================================

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'action',
        'ip_address',
        'created_at',
    )

    search_fields = (
        'action',
        'user__email',
    )

    list_filter = (
        'created_at',
    )

    readonly_fields = (
        'created_at',
    )

    ordering = ('-created_at',)


# =========================================================
# EXCHANGE RATE ADMIN
# =========================================================

@admin.register(ExchangeRate)
class ExchangeRateAdmin(admin.ModelAdmin):

    list_display = (
        'crypto',
        'usd_rate',
        'updated_at',
    )

    search_fields = (
        'crypto',
    )

    readonly_fields = (
        'updated_at',
    )


# =========================================================
# RECEIPT ADMIN
# =========================================================

@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):

    list_display = (
        'receipt_number',
        'transaction',
        'created_at',
    )

    search_fields = (
        'receipt_number',
        'transaction__id',
    )

    readonly_fields = (
        'created_at',
    )