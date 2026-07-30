# =========================================================
# IMPORTS
# =========================================================

import os
from pathlib import Path
from dotenv import load_dotenv

# Language Configuration
from .languages import LANGUAGES, LANGUAGE_CONFIG


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# =========================================================
# ENVIRONMENT VARIABLES
# =========================================================

load_dotenv(BASE_DIR / ".env")


def get_env(name, default=None):
    return os.environ.get(name, default)


def get_bool_env(name, default="False"):
    return get_env(name, default) == "True"


# =========================================================
# SECURITY
# =========================================================

SECRET_KEY = get_env(
    "SECRET_KEY",
    "django-insecure-change-this-in-production"
)

DEBUG = get_bool_env("DEBUG", "True")

ALLOWED_HOSTS = [
    "negofficial.com",
    "www.negofficial.com",
    "admin.negofficial.com",
    "staff.negofficial.com",
    "69.164.253.5",
    "sellfast.pythonanywhere.com",
    ]

CSRF_TRUSTED_ORIGINS = get_env(
    "CSRF_TRUSTED_ORIGINS",
    "https://sellfast.pythonanywhere.com"
).split(",")


# =========================================================
# INSTALLED APPS
# =========================================================

INSTALLED_APPS = [
    # Django Apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third Party Apps
    "rest_framework",
    "captcha",
    "django_user_agents",
    "translator",
    "parler",

    # Local Apps
    "homepage",
    "accounts",
    "newegg_app",
    "wallet",
    "order",
    "cart",
    "seller_wallet",
    "notifications",
    "orders",
    "staff_dashboard",
    "django.contrib.humanize",
    "livechat",
    "channels",
    "languages",
]



PARLER_DEFAULT_LANGUAGE_CODE = "en"

PARLER_ENABLE_CACHING = True

PARLER_LANGUAGES = {

    None: (

        {"code": "en"},

        {"code": "fr"},

        {"code": "de"},

        {"code": "es"},

        {"code": "pt"},

        {"code": "it"},

        {"code": "th"},

        {"code": "ar"},

    ),

    "default": {

        "fallbacks": ["en"],

        "hide_untranslated": False,

    },

}


# =========================================================
# MIDDLEWARE
# =========================================================

MIDDLEWARE = [
    # Security
    "django.middleware.security.SecurityMiddleware",

    "accounts.subdomain_middleware.SubdomainRedirectMiddleware",
    # Sessions
    "django.contrib.sessions.middleware.SessionMiddleware",

    # Language Translation
    "django.middleware.locale.LocaleMiddleware",

    # Common
    "django.middleware.common.CommonMiddleware",

    # CSRF
    "django.middleware.csrf.CsrfViewMiddleware",

    # Authentication
    "django.contrib.auth.middleware.AuthenticationMiddleware",

    "accounts.presence_middleware.UserPresenceMiddleware",

    # Messages
    "django.contrib.messages.middleware.MessageMiddleware",

    # Clickjacking Protection
    "django.middleware.clickjacking.XFrameOptionsMiddleware",

    # Mobile/Desktop Detection
    "django_user_agents.middleware.UserAgentMiddleware",

]


# =========================================================
# URLS / WSGI
# =========================================================

ROOT_URLCONF = "Newegg.urls"

WSGI_APPLICATION = "Newegg.wsgi.application"
ASGI_APPLICATION = "Newegg.asgi.application"


# =========================================================
# TEMPLATES
# =========================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",

        "DIRS": [
            BASE_DIR / "templates"
        ],

        "APP_DIRS": True,

        "OPTIONS": {
            "context_processors": [

                # Request
                "django.template.context_processors.request",

                # Authentication
                "django.contrib.auth.context_processors.auth",

                # Messages
                "django.contrib.messages.context_processors.messages",

                #for orders count
                "orders.context_processors.order_counts",

                # Language Switcher
                "Newegg.context_processors.language_context",
                "notifications.context_processors.notification_context",
            ],
        },
    },
]


# =========================================================
# DATABASE
# =========================================================

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# =========================================================
# PASSWORD VALIDATION
# =========================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# =========================================================
# INTERNATIONALIZATION / LANGUAGES
# =========================================================

# Default Language
LANGUAGE_CODE = "en"

# Default Timezone
TIME_ZONE = "UTC"

# Enable Translation System
USE_I18N = True

# Enable Timezone Support
USE_TZ = True

# Languages From languages.py
LANGUAGES = LANGUAGES

# Language Metadata For Flags
LANGUAGE_CONFIG = LANGUAGE_CONFIG

# Translation Files Location
LOCALE_PATHS = [
    BASE_DIR / "locale",
]


# =========================================================
# STATIC FILES
# =========================================================

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles"

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

# =========================================================
# MEDIA FILES
# =========================================================

MEDIA_URL = "/media/"
#MEDIA_ROOT = BASE_DIR / "media"

MEDIA_ROOT = "/var/www/newegg/media"


# =========================================================
# DJANGO REST FRAMEWORK
# =========================================================

REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],

    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
}


# =========================================================
# AUTH REDIRECTS
# =========================================================

LOGIN_URL = "accounts:login"

LOGIN_REDIRECT_URL = "home"

LOGOUT_REDIRECT_URL = "accounts:login"


# =========================================================
# EMAIL SETTINGS
# =========================================================

EMAIL_BACKEND = get_env(
    "EMAIL_BACKEND",
    "django.core.mail.backends.console.EmailBackend"
    if DEBUG
    else "django.core.mail.backends.smtp.EmailBackend",
)

EMAIL_HOST = get_env("EMAIL_HOST", "")

EMAIL_PORT = int(get_env("EMAIL_PORT", "587"))

EMAIL_USE_TLS = get_bool_env("EMAIL_USE_TLS", "True")

EMAIL_HOST_USER = get_env("EMAIL_HOST_USER", "")

EMAIL_HOST_PASSWORD = get_env("EMAIL_HOST_PASSWORD", "")

DEFAULT_FROM_EMAIL = get_env(
    "DEFAULT_FROM_EMAIL",
    EMAIL_HOST_USER or "no-reply@sellfast.pythonanywhere.com",
)

SERVER_EMAIL = DEFAULT_FROM_EMAIL


# =========================================================
# PRODUCTION SECURITY
# =========================================================

if not DEBUG:

    SECURE_SSL_REDIRECT = True

    SESSION_COOKIE_SECURE = True

    CSRF_COOKIE_SECURE = True

    SECURE_HSTS_SECONDS = 31536000

    SECURE_HSTS_INCLUDE_SUBDOMAINS = True

    SECURE_HSTS_PRELOAD = True

    SECURE_CONTENT_TYPE_NOSNIFF = True

    X_FRAME_OPTIONS = "DENY"


"""
LANGUAGES = [

    ("en", "English"),
    ("fr", "French"),
    ("de", "German"),
    ("es", "Spanish"),
    ("pt", "Portuguese"),
    ("it", "Italian"),
    ("th", "Thai"),
    ("ar", "Arabic"),

]
"""

# =========================================================
# DEFAULT PRIMARY KEY FIELD
# =========================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


CHANNEL_LAYERS = {

    "default": {

        "BACKEND":
        "channels.layers.InMemoryChannelLayer",

    },

}


CSRF_FAILURE_VIEW = "homepage.views.csrf_failure"