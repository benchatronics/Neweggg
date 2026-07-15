# =========================================================
# accounts/forms.py
# =========================================================

import phonenumbers

from captcha.fields import CaptchaField

from django import forms
from django.contrib.auth import (
    authenticate,
    get_user_model,
)
from django.contrib.auth.password_validation import (
    validate_password
)
from django.core.exceptions import ValidationError

from .data.countries import (
    get_country_code_choices,
    get_nationality_choices,
)

from .models import (
    CustomerProfile,
    InvitationCode,
)


User = get_user_model()


# =========================================================
# CONSTANTS
# =========================================================

GENDER_CHOICES = [

    ("", "Select gender"),

    ("male", "Male"),

    ("female", "Female"),

    ("other", "Other"),

]


# =========================================================
# PHONE NORMALIZER
# =========================================================
"""
def normalize_phone_number(
    country_code,
    phone
):

    raw_phone = (
        f"{country_code}{phone}"
        .strip()
    )

    raw_phone = (

        raw_phone

        .replace(" ", "")

        .replace("-", "")

        .replace("(", "")

        .replace(")", "")

    )

    try:

        parsed_phone = (
            phonenumbers.parse(
                raw_phone,
                None
            )
        )

        if not phonenumbers.is_valid_number(
            parsed_phone
        ):

            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        return phonenumbers.format_number(

            parsed_phone,

            phonenumbers.PhoneNumberFormat.E164,

        )

    except phonenumbers.NumberParseException:

        raise forms.ValidationError(
            "Enter a valid phone number."
        )
"""

def normalize_phone_number(country_code, phone):
    phone = (
        phone.strip()
        .replace(" ", "")
        .replace("-", "")
        .replace("(", "")
        .replace(")", "")
    )

    # Remove leading +
    if phone.startswith("+"):
        phone = phone[1:]

    # Remove selected country code if user typed it
    code = country_code.lstrip("+")

    if phone.startswith(code):
        phone = phone[len(code):]

    # Remove leading zero after country code
    if phone.startswith("0"):
        phone = phone[1:]

    raw_phone = f"+{code}{phone}"

    try:
        parsed_phone = phonenumbers.parse(raw_phone, None)

        if not phonenumbers.is_valid_number(parsed_phone):
            raise forms.ValidationError("Enter a valid phone number.")

        return phonenumbers.format_number(
            parsed_phone,
            phonenumbers.PhoneNumberFormat.E164,
        )

    except phonenumbers.NumberParseException:
        raise forms.ValidationError("Enter a valid phone number.")

# =========================================================
# SIGNUP FORM
# =========================================================

class SignupForm(forms.Form):

    # =====================================================
    # PROFILE
    # =====================================================

    shop_logo = forms.ImageField(
        required=False
    )

    legal_name = forms.CharField(
        max_length=150
    )

    country_code = forms.ChoiceField(
        choices=get_country_code_choices(),
        initial="+1"
    )

    phone = forms.CharField(
        max_length=30
    )

    nationality = forms.ChoiceField(
        choices=get_nationality_choices()
    )

    gender = forms.ChoiceField(
        choices=GENDER_CHOICES
    )

    # =====================================================
    # AUTH
    # =====================================================

    email = forms.EmailField()

    password = forms.CharField(

        widget=forms.PasswordInput(

            attrs={
                "autocomplete": "new-password"
            }

        )

    )

    confirm_password = forms.CharField(

        widget=forms.PasswordInput(

            attrs={
                "autocomplete": "new-password"
            }

        )

    )

    # =====================================================
    # INVITATION
    # =====================================================

    invitation_code = forms.CharField(
        max_length=100
    )

    captcha = CaptchaField()

    # =====================================================
    # INIT
    # =====================================================

    def __init__(
        self,
        *args,
        **kwargs
    ):

        super().__init__(
            *args,
            **kwargs
        )

        self.invitation = None

    # =====================================================
    # EMAIL VALIDATION
    # =====================================================

    def clean_email(self):

        email = (

            self.cleaned_data["email"]

            .lower()

            .strip()

        )

        email_exists = User.objects.filter(
            email__iexact=email
        ).exists()

        username_exists = User.objects.filter(
            username__iexact=email
        ).exists()

        if email_exists or username_exists:

            raise forms.ValidationError(
                "This email is already registered."
            )

        return email

    # =====================================================
    # GLOBAL CLEAN
    # =====================================================

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get(
            "password"
        )

        confirm_password = cleaned_data.get(
            "confirm_password"
        )

        country_code = cleaned_data.get(
            "country_code"
        )

        phone = cleaned_data.get(
            "phone"
        )

        invitation_code = (

            cleaned_data.get(
                "invitation_code",
                ""
            )

            .strip()

        )

        # =================================================
        # PASSWORD MATCH
        # =================================================

        if password and confirm_password:

            if password != confirm_password:

                self.add_error(

                    "confirm_password",

                    "Passwords do not match."

                )

            else:

                try:

                    validate_password(password)

                except ValidationError as error:

                    self.add_error(
                        "password",
                        error
                    )

        # =================================================
        # PHONE NORMALIZATION
        # =================================================

        if country_code and phone:

            normalized_phone = (
                normalize_phone_number(
                    country_code,
                    phone
                )
            )

            phone_exists = (

                CustomerProfile.objects

                .filter(
                    phone=normalized_phone
                )

                .exists()

            )

            if phone_exists:

                self.add_error(

                    "phone",

                    "This phone number is already registered."

                )

            else:

                cleaned_data["phone"] = (
                    normalized_phone
                )

        # =================================================
        # INVITATION REQUIRED
        # =================================================

        if not invitation_code:

            self.add_error(

                "invitation_code",

                "Invitation code is required."

            )

            return cleaned_data

        # =================================================
        # INVITATION VALIDATION
        # =================================================

        invitation = (

            InvitationCode.objects

            .select_related(
                'created_by'
            )

            .filter(
                code__iexact=invitation_code
            )

            .first()

        )

        if invitation is None:

            self.add_error(

                "invitation_code",

                "Invalid invitation code."

            )

            return cleaned_data

        # =================================================
        # INVITATION USABILITY
        # =================================================

        if not invitation.can_be_used:

            self.add_error(

                "invitation_code",

                "This invitation code is no longer available."

            )

            return cleaned_data

        # =================================================
        # STAFF VALIDATION
        # =================================================

        if not invitation.created_by.is_active:

            self.add_error(

                "invitation_code",

                "Invitation owner unavailable."

            )

            return cleaned_data

        self.invitation = invitation

        return cleaned_data


# =========================================================
# COMPLETE PROFILE FORM
# =========================================================

class CompleteProfileForm(
    forms.ModelForm
):

    country_code = forms.ChoiceField(
        choices=get_country_code_choices(),
        initial="+1"
    )

    nationality = forms.ChoiceField(
        choices=get_nationality_choices()
    )

    gender = forms.ChoiceField(
        choices=GENDER_CHOICES
    )

    class Meta:

        model = CustomerProfile

        fields = [

            "shop_logo",

            "legal_name",

            "country_code",

            "phone",

            "nationality",

            "gender",

        ]

    # =====================================================
    # PHONE VALIDATION
    # =====================================================

    def clean(self):

        cleaned_data = super().clean()

        country_code = cleaned_data.get(
            "country_code"
        )

        phone = cleaned_data.get(
            "phone"
        )

        if country_code and phone:

            normalized_phone = (
                normalize_phone_number(
                    country_code,
                    phone
                )
            )

            phone_exists = (

                CustomerProfile.objects

                .exclude(pk=self.instance.pk)

                .filter(
                    phone=normalized_phone
                )

                .exists()

            )

            if phone_exists:

                self.add_error(

                    "phone",

                    "This phone number is already registered."

                )

            else:

                cleaned_data["phone"] = (
                    normalized_phone
                )

        return cleaned_data


# =========================================================
# LOGIN FORM
# =========================================================
# =========================================================
# LOGIN FORM
# =========================================================

class LoginForm(forms.Form):

    country_code = forms.ChoiceField(

        choices=get_country_code_choices(),

        initial="+1",

        required=False,

    )

    identifier = forms.CharField(

        max_length=150,

        label="Email or phone number",

        widget=forms.TextInput(

            attrs={

                "placeholder": (
                    "Email or phone number"
                ),

                "autocomplete": "username",

            }

        ),

    )

    password = forms.CharField(

        widget=forms.PasswordInput(

            attrs={

                "placeholder": "Password",

                "autocomplete": (
                    "current-password"
                ),

            }

        )

    )

    # =====================================================
    # LOGIN VALIDATION
    # =====================================================

    def clean(self):

        cleaned_data = super().clean()

        identifier = (

            cleaned_data

            .get("identifier", "")

            .strip()

        )

        country_code = (

            cleaned_data

            .get("country_code", "")

            .strip()

        )

        password = cleaned_data.get(
            "password"
        )

        if not identifier or not password:

            return cleaned_data

        user = None

        # =================================================
        # EMAIL LOGIN
        # =================================================

        if "@" in identifier:

            matched_user = (

                User.objects

                .filter(
                    email__iexact=identifier.lower()
                )

                .order_by("-id")

                .first()

            )

            if matched_user:

                user = authenticate(

                    username=(
                        matched_user
                        .get_username()
                    ),

                    password=password,

                )

        # =================================================
        # PHONE LOGIN
        # =================================================

        else:

            try:

                normalized_phone = (
                    normalize_phone_number(
                        country_code,
                        identifier
                    )
                )

                profile = (

                    CustomerProfile.objects

                    .select_related(
                        "user"
                    )

                    .filter(
                        phone=normalized_phone
                    )

                    .order_by("-id")

                    .first()

                )

                if profile:

                    user = authenticate(

                        username=(
                            profile.user
                            .get_username()
                        ),

                        password=password,

                    )

            except forms.ValidationError:

                user = None

            except (

                phonenumbers.NumberParseException,

                ValueError,

            ):

                user = None

        # =================================================
        # INVALID LOGIN
        # =================================================

        if user is None:

            raise forms.ValidationError(

                "Invalid email/phone number or password."

            )

        # =================================================
        # PROFILE CHECK
        # =================================================

        if hasattr(
            user,
            "customer_profile"
        ):

            profile = (
                user.customer_profile
            )

            if profile.login_locked:

                raise forms.ValidationError(

                    "This account is temporarily locked."

                )

            if profile.account_status != "active":

                raise forms.ValidationError(

                    "This account has been restricted."

                )

        cleaned_data["user"] = user

        return cleaned_data



