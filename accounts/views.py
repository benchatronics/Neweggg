# =========================================================
# accounts/views.py
# =========================================================
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from newegg_app.warehouse_store_view import get_user_store
from accounts.forms import CompleteProfileForm

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from django.contrib import messages

from django.contrib.auth import (

    get_user_model,

    login,

    logout,

)

from django.contrib.auth.decorators import (
    login_required
)

from django.db import transaction
from django.db.models import F

from django.shortcuts import (
    redirect,
    render,
)

from .forms import (

    CompleteProfileForm,

    LoginForm,

    SignupForm,

)

from .models import (

    CustomerProfile,

    InvitationCode,

)


User = get_user_model()

from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import redirect



@login_required
def mobile_pin_view(request):

    withdrawal_pin = getattr(
        request.user,
        "withdrawal_pin",
        None
    )

    context = {

        "withdrawal_pin": withdrawal_pin,

        "has_pin": (
            withdrawal_pin is not None
        ),

    }

    return render(
        request,
        "accounts/mobile_pin_settings.html",
        context
    )

@login_required
def password_view(request):

    form = PasswordChangeForm(
        request.user
    )

    context = {
        "form": form,
    }

    if request.user_agent.is_mobile:

        return render(
            request,
            "accounts/mobile_password.html",
            context
        )

    elif request.user_agent.is_tablet:

        return render(
            request,
            "accounts/mobile_password.html",
            context
        )

    return render(
        request,
        "accounts/password_desktop.html",
        context
    )


@login_required
def change_password_view(request):

    if request.method != "POST":

        return redirect(
            "accounts:password"
        )

    form = PasswordChangeForm(
        request.user,
        request.POST
    )

    if form.is_valid():

        user = form.save()

        update_session_auth_hash(
            request,
            user
        )

        messages.success(
            request,
            "Password changed successfully."
        )

    else:

        messages.error(
            request,
            "Please check and correct the errors below. \nif you added country code your number remove it, because it is there by default"
        )

    if request.user_agent.is_mobile:

        return redirect(
            "accounts:password"
        )

    return redirect(
        "/accounts/setting?tab=password"
    )

@login_required
def settings_view(request):

    profile = request.user.customer_profile

    store = get_user_store(
        request.user
    )

    # ============================================
    # PROFILE UPDATE
    # ============================================

    if request.method == "POST":

        # ========================================
        # DELETE IMAGE
        # ========================================

        if "delete_image" in request.POST:

            if profile.shop_logo:

                profile.shop_logo.delete(
                    save=False
                )

                profile.shop_logo = None

                profile.save(
                    update_fields=[
                        "shop_logo"
                    ]
                )

                messages.success(
                    request,
                    "Profile image deleted successfully."
                )

            return redirect("/accounts/setting?tab=profile")

        # ========================================
        # UPDATE PROFILE
        # ========================================

        form = CompleteProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            profile = form.save(
                commit=False
            )

            profile.is_profile_completed = True

            profile.save()

            # ====================================
            # STORE NAME
            # ====================================

            store_name = (
                request.POST.get(
                    "store_name",
                    ""
                )
                .strip()
            )

            if store_name:

                store.name = store_name

                store.save(
                    update_fields=[
                        "name"
                    ]
                )

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect("/accounts/setting?tab=profile")

        messages.error(
            request,
            "Please correct the errors below and also check your mobile number , if you added country code remove it."
        )

    else:

        form = CompleteProfileForm(
            instance=profile
        )

    wallet = getattr(
        request.user,
        "wallet",
        None
    )

    withdrawal_pin = getattr(
        request.user,
        "withdrawal_pin",
        None
    )

    context = {

        "profile": profile,

        "store": store,

        "wallet": wallet,

        "withdrawal_pin": withdrawal_pin,

        "form": form, "active_tab": "settings",

    }

    # ============================================
    # MOBILE
    # ============================================

    if request.user_agent.is_mobile:

        return render(
            request,
            "accounts/settings_base_mobile.html",
            context
        )

    # ============================================
    # TABLET
    # ============================================

    elif request.user_agent.is_tablet:

        return render(
            request,
            "newegg/settings_mobile.html",
            context
        )

    # ============================================
    # DESKTOP
    # ============================================

    return render(
        request,
        "accounts/settings_desktop.html",
        context
    )


@login_required
def mobile_profile_view(request):

    profile = request.user.customer_profile

    store = get_user_store(
        request.user
    )

    if request.method == "POST":

        # ========================================
        # DELETE IMAGE
        # ========================================

        if "delete_image" in request.POST:

            if profile.shop_logo:

                profile.shop_logo.delete(
                    save=False
                )

                profile.shop_logo = None

                profile.save(
                    update_fields=[
                        "shop_logo"
                    ]
                )

                messages.success(
                    request,
                    "Profile image deleted successfully."
                )

            return redirect(
                "accounts:mobile_profile"
            )

        # ========================================
        # UPDATE PROFILE
        # ========================================

        form = CompleteProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            profile = form.save(
                commit=False
            )

            profile.is_profile_completed = True

            profile.save()

            # ====================================
            # STORE NAME
            # ====================================

            store_name = (
                request.POST.get(
                    "store_name",
                    ""
                )
                .strip()
            )

            if store_name:

                store.name = store_name

                store.save(
                    update_fields=[
                        "name"
                    ]
                )

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect(
                "accounts:mobile_profile"
            )

        # ========================================
        # FORM ERRORS
        # ========================================

        messages.error(
            request,
            "Please check and correct the errors below. \n remove the country code if you have added it , \n country code is there by default"
        )

    else:

        form = CompleteProfileForm(
            instance=profile
        )

    context = {

        "profile": profile,

        "store": store,

        "form": form,

    }

    return render(
        request,
        "accounts/mobile_profile.html",
        context
    )

def lang_view(request):
    return render(
        request,
        "accounts/language_settings.html",
        {
            "active_page": "language",
        }
    )

# =========================================================
# SIGNUP VIEW
# =========================================================

def signup_view(request):

    if request.user.is_authenticated:

        return redirect("home")

    form = SignupForm(

        request.POST or None,

        request.FILES or None,

    )

    if request.method == "POST" and form.is_valid():

        email = form.cleaned_data["email"]

        password = form.cleaned_data["password"]

        invitation = form.invitation

        invited_by = invitation.created_by

        with transaction.atomic():

            # =================================================
            # CREATE USER
            # =================================================

            user = User.objects.create_user(

                username=email,

                email=email,

                password=password,

            )

            # =================================================
            # CREATE PROFILE
            # =================================================

            profile, created = (

                CustomerProfile.objects

                .get_or_create(
                    user=user
                )

            )

            # =================================================
            # PROFILE DATA
            # =================================================

            profile.shop_logo = (
                form.cleaned_data.get(
                    "shop_logo"
                )
            )

            profile.legal_name = (
                form.cleaned_data.get(
                    "legal_name"
                )
            )

            profile.country_code = (
                form.cleaned_data.get(
                    "country_code"
                )
            )

            profile.phone = (
                form.cleaned_data.get(
                    "phone"
                )
            )

            profile.nationality = (
                form.cleaned_data.get(
                    "nationality"
                )
            )

            profile.gender = (
                form.cleaned_data.get(
                    "gender"
                )
            )

            # =================================================
            # INVITATION
            # =================================================

            profile.invitation = invitation

            profile.invited_by = invited_by

            # =================================================
            # STAFF ASSIGNMENT
            # =================================================

            profile.assigned_staff = invited_by

            print(
                "BEFORE SAVE:",
                profile.user.email,
                profile.invitation,
                profile.invited_by,
                profile.assigned_staff,
            )

            profile.save()

            profile.refresh_from_db()

            print(
                "AFTER SAVE:",
                profile.user.email,
                profile.invitation,
                profile.invited_by,
                profile.assigned_staff,
            )

            # =================================================
            # UPDATE INVITATION
            # =================================================

            InvitationCode.objects.filter(

                pk=invitation.pk

            ).update(

                used_count=(
                    F("used_count") + 1
                )

            )

            invitation.refresh_from_db()

            # =================================================
            # AUTO CONSUME
            # =================================================

            if (

                invitation.used_count

                >=

                invitation.max_uses

            ):

                invitation.is_consumed = True

                invitation.save(
                    update_fields=[
                        "is_consumed"
                    ]
                )

        # =====================================================
        # LOGIN USER
        # =====================================================

        login(request, user)

        messages.success(

            request,

            "Account created successfully."

        )

        return redirect("newegg_app:dashboard")

    return render(

        request,

        "accounts/signup.html",

        {

            "form": form

        }

    )

# =========================================================
# COMPLETE PROFILE VIEW
# =========================================================

@login_required
def complete_profile_view(request):

    profile = (
        request.user.customer_profile
    )

    # =====================================================
    # ALREADY COMPLETED
    # =====================================================

    if profile.is_profile_completed:

        return redirect("newegg_app:dashboard")

    form = CompleteProfileForm(

        request.POST or None,

        request.FILES or None,

        instance=profile,

    )

    if request.method == "POST" and form.is_valid():

        profile = form.save(
            commit=False
        )

        profile.is_profile_completed = True

        profile.save()

        # =================================================
        # UPDATE USER FIRST NAME
        # =================================================

        if profile.legal_name:

            request.user.first_name = (
                profile.legal_name
            )

            request.user.save(
                update_fields=[
                    "first_name"
                ]
            )

        messages.success(

            request,

            "Profile completed successfully."

        )

        return redirect("newegg_app:dashboard")

    return render(

        request,

        "accounts/complete_profile.html",

        {

            "form": form

        }

    )


# =========================================================
# LOGIN VIEW
# =========================================================

def login_view(request):

    if request.user.is_authenticated:

        return redirect("newegg_app:dashboard")

    form = LoginForm(
        request.POST or None
    )

    if request.method == "POST" and form.is_valid():

        user = form.cleaned_data["user"]

        # =================================================
        # LOGIN
        # =================================================

        login(request, user)

        # =================================================
        # PROFILE
        # =================================================

        profile, created = (

            CustomerProfile.objects

            .get_or_create(
                user=user
            )

        )

        # =================================================
        # TRACK LOGIN
        # =================================================

        ip_address = request.META.get(
            "REMOTE_ADDR"
        )

        user_agent = request.META.get(

            "HTTP_USER_AGENT",

            ""

        )

        profile.last_login_ip = (
            ip_address
        )

        profile.last_device = (
            user_agent
        )

        profile.failed_login_attempts = 0

        profile.save(

            update_fields=[

                "last_login_ip",

                "last_device",

                "failed_login_attempts",

            ]

        )

        messages.success(

            request,

            "Logged in successfully."

        )

        # =================================================
        # FORCE PROFILE COMPLETION
        # =================================================

        if not profile.is_profile_completed:

            return redirect(
                "accounts:complete_profile"
            )

        return redirect("newegg_app:dashboard")

    return render(

        request,

        "accounts/login.html",

        {

            "form": form

        }

    )




from django.contrib.auth import login, get_user_model
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone

from .models import ImpersonationLog

User = get_user_model()


def superuser_required(view_func):
    return user_passes_test(
        lambda u: u.is_authenticated and u.is_superuser
    )(view_func)


# =====================================================
# START IMPERSONATION
# =====================================================
# =====================================================
# START IMPERSONATION
# =====================================================
@superuser_required
def start_impersonation(request, user_id):

    customer = get_object_or_404(User, pk=user_id)

    if customer == request.user:
        messages.error(request, "You cannot impersonate yourself.")
        return redirect("admin:index")

    admin_id = request.user.id

    login(
        request,
        customer,
        backend="django.contrib.auth.backends.ModelBackend",
    )

    request.session["impersonator_id"] = admin_id

    ImpersonationLog.objects.create(
        admin_id=admin_id,
        customer=customer,
        ip_address=request.META.get("REMOTE_ADDR"),
        user_agent=request.META.get("HTTP_USER_AGENT", ""),
        active=True,
    )

    messages.success(
        request,
        f"You are now impersonating {customer.email}.",
    )

    return redirect("newegg_app:dashboard")

# =====================================================
# STOP IMPERSONATION
# =====================================================
# =====================================================
# STOP IMPERSONATION
# =====================================================

@login_required
def stop_impersonation(request):

    impersonator_id = request.session.get(
        "impersonator_id"
    )

    if not impersonator_id:

        return redirect("newegg_app:dashboard")

    # Store the impersonated customer before login()
    customer = request.user

    admin = get_object_or_404(
        User,
        pk=impersonator_id,
    )

    # Close the impersonation log first
    ImpersonationLog.objects.filter(
        admin=admin,
        customer=customer,
        active=True,
    ).update(
        active=False,
        ended_at=timezone.now(),
    )

    # Switch back to the admin account
    login(
        request,
        admin,
        backend="django.contrib.auth.backends.ModelBackend",
    )

    # Remove the impersonation flag
    request.session.pop(
        "impersonator_id",
        None,
    )

    messages.success(
        request,
        f"You have returned to your administrator account.",
    )

    return redirect("/django-admin/")

# =========================================================
# LOGOUT VIEW
# =========================================================

@login_required
def logout_view(request):

    logout(request)

    messages.success(

        request,

        "Logged out successfully."

    )

    return redirect("accounts:login")