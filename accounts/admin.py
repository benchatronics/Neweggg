# =========================================================
# accounts/admin.py
# =========================================================

from django.contrib import admin, messages

from django.contrib.auth.forms import (
    AdminPasswordChangeForm
)

from django.shortcuts import (
    redirect,
    render,
)

from django.urls import (
    path,
    reverse,
)

from django.utils.html import (
    format_html
)

from .data.countries import (
    get_country_name
)

from .models import (

    CustomerProfile,

    InvitationCode,

)


# =========================================================
# INVITATION CODE ADMIN
# =========================================================

@admin.register(InvitationCode)
class InvitationCodeAdmin(
    admin.ModelAdmin
):

    list_display = (

        "code",

        "created_by",

        "is_active",

        "is_consumed",

        "max_uses",

        "used_count",

        "expires_at",

        "created_at",

    )

    search_fields = (

        "code",

        "created_by__email",

        "created_by__username",

    )

    list_filter = (

        "is_active",

        "is_consumed",

        "created_at",

        "expires_at",

    )

    readonly_fields = (

        "used_count",

        "created_at",

        "updated_at",

    )

    ordering = ("-created_at",)

    fieldsets = (

        (

            "Invitation Details",

            {

                "fields": (

                    "code",

                    "created_by",

                )

            },

        ),

        (

            "Usage Controls",

            {

                "fields": (

                    "is_active",

                    "is_consumed",

                    "max_uses",

                    "used_count",

                    "expires_at",

                )

            },

        ),

        (

            "Timestamps",

            {

                "fields": (

                    "created_at",

                    "updated_at",

                )

            },

        ),

    )


# =========================================================
# CUSTOMER PROFILE ADMIN
# =========================================================

@admin.register(CustomerProfile)
class CustomerProfileAdmin(
    admin.ModelAdmin
):

    # =====================================================
    # LIST DISPLAY
    # =====================================================

    list_display = (

        "display_name",

        "user",

        "phone",

        "display_nationality",

        "gender",

        "account_status",

        "is_email_verified",

        "is_kyc_verified",

        "withdrawals_locked",

        "invited_by",

        "assigned_staff",

        "display_invitation",

        "reset_password_link",

        "impersonate_link",

        "created_at",

    )

    # =====================================================
    # SEARCH
    # =====================================================

    search_fields = (

        "legal_name",

        "user__email",

        "user__username",

        "phone",

        "referral_code",

        "assigned_staff__email",

        "assigned_staff__username",

    )

    # =====================================================
    # FILTERS
    # =====================================================

    list_filter = (

        "gender",

        "account_status",

        "is_email_verified",

        "is_kyc_verified",

        "withdrawals_locked",

        "deposits_locked",

        "login_locked",

        "assigned_staff",

        "created_at",

    )

    # =====================================================
    # READONLY
    # =====================================================

    readonly_fields = (

        "created_at",

        "updated_at",

        "failed_pin_attempts",

        "failed_login_attempts",

        "last_login_ip",

        "last_device",

    )

    ordering = ("-created_at",)

    # =====================================================
    # FIELDSETS
    # =====================================================

    fieldsets = (

        (

            "Basic Information",

            {

                "fields": (

                    "user",

                    "shop_logo",

                    "legal_name",

                    "phone",

                    "country_code",

                    "nationality",

                    "gender",

                    "is_profile_completed",

                )

            },

        ),

        (

            "Invitation / Referral",

            {

                "fields": (

                    "invitation",

                    "invited_by",

                    "assigned_staff",

                    "referral_code",

                    "referral_count",

                    "referral_earnings",

                )

            },

        ),

        (

            "Account Security",

            {

                "fields": (

                    "account_status",

                    "is_email_verified",

                    "is_kyc_verified",

                    "withdrawals_locked",

                    "deposits_locked",

                    "login_locked",

                )

            },

        ),

        (

            "Fraud Monitoring",

            {

                "fields": (

                    "failed_pin_attempts",

                    "failed_login_attempts",

                    "last_login_ip",

                    "last_device",

                )

            },

        ),

        (

            "Timestamps",

            {

                "fields": (

                    "created_at",

                    "updated_at",

                )

            },

        ),

    )

    # =====================================================
    # DISPLAY METHODS
    # =====================================================

    @admin.display(description="Customer")
    def display_name(
        self,
        obj
    ):

        if obj.legal_name:

            return obj.legal_name

        return obj.user.email

    @admin.display(description="Nationality")
    def display_nationality(
        self,
        obj
    ):

        if not obj.nationality:

            return "-"

        return get_country_name(
            obj.nationality
        )

    @admin.display(description="Invitation")
    def display_invitation(
        self,
        obj
    ):

        if not obj.invitation:

            return "-"

        return obj.invitation.code

    # =====================================================
    # RESET PASSWORD LINK
    # =====================================================

    @admin.display(description="Reset Password")
    def reset_password_link(
        self,
        obj
    ):

        url = reverse(

            "admin:accounts_customerprofile_reset_password",

            args=[obj.pk],

        )

        return format_html(

            '<a class="button" href="{}">Reset Password</a>',

            url,

        )


    @admin.display(description="Login As")
    def impersonate_link(self, obj):
        if obj.user.is_superuser:
            return "-"

        url = reverse(
            "admin:accounts_customerprofile_impersonate",
            args=[obj.pk],
            )
        return format_html(

        '<a class="button" '
        'style="background:#f58220;'
        'color:white;'
        'padding:6px 12px;'
        'border-radius:5px;'
        'text-decoration:none;" '
        'href="{}">'
        'Impersonate'
        '</a>',

        url,

    )

    # =====================================================
    # RESTRICT STAFF VISIBILITY
    # =====================================================

    def get_queryset(
        self,
        request
    ):

        qs = super().get_queryset(
            request
        )

        # =================================================
        # SUPERUSER
        # =================================================

        if request.user.is_superuser:

            return qs

        # =================================================
        # STAFF
        # =================================================

        return qs.filter(
            assigned_staff=request.user
        )

    # =====================================================
    # AUTO ASSIGN STAFF
    # =====================================================

    def save_model(
        self,
        request,
        obj,
        form,
        change
    ):

        # =================================================
        # AUTO ASSIGN STAFF
        # =================================================

        if (

            request.user.is_staff

            and

            not request.user.is_superuser

            and

            not obj.assigned_staff

        ):

            obj.assigned_staff = (
                request.user
            )

        super().save_model(

            request,

            obj,

            form,

            change

        )

    # =====================================================
    # CUSTOM URLS
    # =====================================================

    def get_urls(self):

        urls = super().get_urls()

        custom_urls = [

            path("<int:profile_id>/impersonate/", self.admin_site.admin_view(
                self.impersonate_customer
                ),
                name="accounts_customerprofile_impersonate",
                ),

            path(

                "<int:profile_id>/reset-password/",

                self.admin_site.admin_view(
                    self.reset_customer_password
                ),

                name=(
                    "accounts_customerprofile_reset_password"
                ),

            ),

        ]

        return custom_urls + urls

    # =====================================================
    # RESET PASSWORD VIEW
    # =====================================================

    def reset_customer_password(

        self,

        request,

        profile_id

    ):

        profile = self.get_object(

            request,

            profile_id

        )

        # =================================================
        # PROFILE NOT FOUND
        # =================================================

        if profile is None:

            messages.error(

                request,

                "Customer profile not found."

            )

            return redirect(

                "admin:accounts_customerprofile_changelist"

            )

        # =================================================
        # SECURITY CHECK
        # =================================================

        if (

            not request.user.is_superuser

            and

            profile.assigned_staff
            != request.user

        ):

            messages.error(

                request,

                (

                    "You are not allowed "

                    "to reset this user's password."

                ),

            )

            return redirect(

                "admin:accounts_customerprofile_changelist"

            )

        # =================================================
        # PASSWORD RESET
        # =================================================

        if request.method == "POST":

            form = AdminPasswordChangeForm(

                profile.user,

                request.POST

            )

            if form.is_valid():

                form.save()

                messages.success(

                    request,

                    (

                        f"Password reset "

                        f"successfully for "

                        f"{profile}."

                    ),

                )

                return redirect(

                    "admin:accounts_customerprofile_changelist"

                )

        else:

            form = AdminPasswordChangeForm(
                profile.user
            )

        context = {

            **self.admin_site.each_context(
                request
            ),

            "title": (
                f"Reset password for {profile}"
            ),

            "form": form,

            "profile": profile,

        }

        return render(

            request,

            "accounts/reset_customer_password.html",

            context,

        )

    # =====================================================
    # IMPERSONATE CUSTOMER
    # =====================================================

    def impersonate_customer(self, request, profile_id,):
        profile = self.get_object( request, profile_id,)

        if profile is None:
            messages.error(request, "Customer profile not found.",)
            return redirect(

        "admin:accounts_customerprofile_changelist",

    )

        if not request.user.is_superuser:
            messages.error( request,

        "Only superusers can impersonate customers.",)
            return redirect(

        "admin:accounts_customerprofile_changelist",

    )

        return redirect( reverse( "accounts:start_impersonation",

        args=[profile.user.id],)
        )



