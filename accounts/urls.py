# =========================================================
# accounts/urls.py
# =========================================================

from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views

from . import views

app_name = "accounts"

urlpatterns = [

    path("signup/", views.signup_view, name="signup"),

    path("login/", views.login_view, name="login"),

    path("logout/", views.logout_view, name="logout"),

    # =====================================================
    # COMPLETE PROFILE
    # =====================================================

    path(
        "complete-profile/",
        views.complete_profile_view,
        name="complete_profile",
    ),

    # =====================================================
    # PASSWORD RESET
    # =====================================================

    # Forgotten password: enter email
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="accounts/password_reset.html",
            email_template_name="accounts/password_reset_email.html",
            subject_template_name="accounts/password_reset_subject.txt",
            success_url=reverse_lazy(
                "accounts:password_reset_done"
            ),
        ),
        name="password_reset",
    ),

    # Email sent page
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="accounts/password_reset_done.html",
        ),
        name="password_reset_done",
    ),



    # Reset link page
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset_confirm.html",
            success_url=reverse_lazy(
                "accounts:password_reset_complete"
            ),
        ),
        name="password_reset_confirm",
    ),

    # Password changed page
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),

    path(
    "settings/profile/",
    views.mobile_profile_view,
    name="mobile_profile",
),
    path("setting", views.settings_view, name="settings",),
    path("language/", views.lang_view, name="language",),

    path(
    "settings/password/",
    views.password_view,
    name="password",
),
    path(
    "settings/pin/",
    views.mobile_pin_view,
    name="mobile_pin",
),

    path(
    "impersonate/<int:user_id>/",
    views.start_impersonation,
    name="start_impersonation",
),

    path(
    "stop-impersonation/",
    views.stop_impersonation,
    name="stop_impersonation",
),


    path("change-password/", views.change_password_view, name="change_password",),

]