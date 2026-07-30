# Newegg/languages.py

LANGUAGE_CONFIG = {
    "en": {
        "name": "English",
        "country_code": "gb",
    },

    "fr": {
        "name": "French",
        "country_code": "fr",
    },

    "de": {
        "name": "German",
        "country_code": "de",
    },

    "es": {
        "name": "Spanish",
        "country_code": "es",
    },

    "it": {
        "name": "Italian",
        "country_code": "it",
    },


    "th": {
        "name": "Thai",
        "country_code": "th",
    },



    "pt": {
        "name": "Portuguese",
        "country_code": "pt",
    },

    "ar": {
        "name": "Arabic",
        "country_code": "sa",
    },
}


LANGUAGES = [
    (code, data["name"])
    for code, data in LANGUAGE_CONFIG.items()
]