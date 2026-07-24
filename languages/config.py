from newegg_app.models import (
    Store,
    StoreProduct,
    WarehouseCategory,
    WarehouseProduct,
)


TRANSLATABLE_MODELS = [

    {
        "model": WarehouseCategory,
        "fields": [
            "name",
        ],
    },

    {
        "model": WarehouseProduct,
        "fields": [
            "name",
            "description",
        ],
    },

    {
        "model": Store,
        "fields": [
            "name",
        ],
    },

    {
        "model": StoreProduct,
        "fields": [
            "name",
            "description",
        ],
    },

]