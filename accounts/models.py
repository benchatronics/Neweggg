from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils import timezone



class UserPresence(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    last_seen = models.DateTimeField(
        auto_now=True
    )

# =========================================================
# CUSTOMER ADDRESS
# =========================================================

from django.db import models
from django.conf import settings


class CustomerAddress(models.Model):

    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name="addresses",

    )

    full_name = models.CharField(
        max_length=150
    )

    phone = models.CharField(
        max_length=30
    )

    country = models.CharField(
        max_length=100
    )

    state = models.CharField(
        max_length=100
    )

    city = models.CharField(
        max_length=100
    )

    address_line_1 = models.CharField(
        max_length=255
    )

    address_line_2 = models.CharField(

        max_length=255,

        blank=True,

        null=True,

    )

    postal_code = models.CharField(

        max_length=50,

        blank=True,

        null=True,

    )

    is_default = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-is_default"]

    def __str__(self):

        return (

            f"{self.full_name} - "

            f"{self.city}"

        )

# =========================================================
# INVITATION CODE MODEL
# =========================================================

class InvitationCode(models.Model):

    code = models.CharField(
        max_length=100,
        unique=True,
        db_index=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_invitation_codes",
    )

    is_active = models.BooleanField(
        default=True
    )

    is_consumed = models.BooleanField(
        default=False
    )

    max_uses = models.PositiveIntegerField(
        default=1
    )

    used_count = models.PositiveIntegerField(
        default=0
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        verbose_name = "Invitation Code"

        verbose_name_plural = (
            "Invitation Codes"
        )

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["code"]),

            models.Index(fields=["is_active"]),

            models.Index(fields=["created_at"]),

        ]

    def __str__(self):

        return self.code

    # =====================================================
    # HAS EXPIRED
    # =====================================================

    @property
    def has_expired(self):

        if not self.expires_at:

            return False

        return timezone.now() > self.expires_at

    # =====================================================
    # CAN BE USED
    # =====================================================

    @property
    def can_be_used(self):

        if not self.is_active:

            return False

        if self.is_consumed:

            return False

        if self.has_expired:

            return False

        return self.used_count < self.max_uses


# =========================================================
# CUSTOMER PROFILE MODEL
# =========================================================

class CustomerProfile(models.Model):

    # =====================================================
    # GENDER
    # =====================================================

    GENDER_CHOICES = [

        ("male", "Male"),

        ("female", "Female"),

        ("other", "Other"),

    ]

    # =====================================================
    # ACCOUNT STATUS
    # =====================================================

    ACCOUNT_STATUS = [

        ("active", "Active"),

        ("suspended", "Suspended"),

        ("banned", "Banned"),

    ]

    # =====================================================
    # USER
    # =====================================================

    user = models.OneToOneField(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name="customer_profile",

    )

    # =====================================================
    # INVITATION / REFERRAL
    # =====================================================

    invited_by = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="invited_customers",

    )

    invitation = models.ForeignKey(

        InvitationCode,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="customers",

    )

    referral_code = models.CharField(

        max_length=100,

        unique=True,

        blank=True,

        null=True

    )

    referral_earnings = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal("0.00")

    )

    referral_count = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # STAFF MANAGEMENT
    # =====================================================

    assigned_staff = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='managed_customers',

    )

    # =====================================================
    # PROFILE
    # =====================================================

    shop_logo = models.ImageField(

        upload_to="shop_logos/",

        blank=True,

        null=True

    )

    legal_name = models.CharField(

        max_length=150,

        blank=True,

        null=True

    )

    country_code = models.CharField(

        max_length=10,

        blank=True,

        null=True

    )

    phone = models.CharField(

        max_length=30,

        unique=True,

        blank=True,

        null=True

    )

    nationality = models.CharField(

        max_length=100,

        blank=True,

        null=True

    )

    gender = models.CharField(

        max_length=20,

        choices=GENDER_CHOICES,

        blank=True,

        null=True

    )

    is_profile_completed = models.BooleanField(
        default=False
    )

    # =====================================================
    # SECURITY / ACCOUNT STATE
    # =====================================================

    account_status = models.CharField(

        max_length=20,

        choices=ACCOUNT_STATUS,

        default="active"

    )

    is_email_verified = models.BooleanField(
        default=False
    )

    is_kyc_verified = models.BooleanField(
        default=False
    )

    withdrawals_locked = models.BooleanField(
        default=False
    )

    deposits_locked = models.BooleanField(
        default=False
    )

    login_locked = models.BooleanField(
        default=False
    )

    # =====================================================
    # FRAUD / SECURITY TRACKING
    # =====================================================

    failed_pin_attempts = models.PositiveIntegerField(
        default=0
    )

    failed_login_attempts = models.PositiveIntegerField(
        default=0
    )

    last_login_ip = models.GenericIPAddressField(

        null=True,

        blank=True

    )

    last_device = models.TextField(

        blank=True,

        null=True

    )

    # =====================================================
    # TIMESTAMPS
    # =====================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        verbose_name = "Customer Profile"

        verbose_name_plural = (
            "Customer Profiles"
        )

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["account_status"]),

            models.Index(fields=["created_at"]),

            models.Index(fields=["is_kyc_verified"]),

            models.Index(fields=["is_email_verified"]),

            models.Index(fields=["assigned_staff"]),

            models.Index(fields=["invited_by"]),

        ]

    # =====================================================
    # STRING
    # =====================================================

    def __str__(self):

        if self.legal_name:

            return self.legal_name

        return str(self.user)

    # =====================================================
    # STAFF REASSIGNMENT
    # =====================================================

    def assign_staff(
        self,
        staff_user
    ):

        self.assigned_staff = (
            staff_user
        )

        self.save(
            update_fields=[

                'assigned_staff',

                'updated_at',

            ]
        )

    # =====================================================
    # ACCOUNT ACTIVE CHECK
    # =====================================================

    @property
    def is_account_active(self):

        return (

            self.account_status == 'active'

            and

            not self.login_locked

        )

    # =====================================================
    # SECURITY CHECK
    # =====================================================

    @property
    def can_make_payments(self):

        return (

            not self.withdrawals_locked

            and

            self.account_status == 'active'

        )



# =========================================================
# IMPERSONATION LOG
# =========================================================

class ImpersonationLog(models.Model):

    admin = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="impersonations_started",
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="impersonated_sessions",
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    ended_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
    )

    user_agent = models.TextField(
        blank=True,
        null=True,
    )

    active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = [
            "-started_at"
        ]

    def __str__(self):

        return (

            f"{self.admin} → "

            f"{self.customer}"

        )
