from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path("livechat/", include("livechat.urls")),
    path("django-admin/", admin.site.urls),
    path("staff/", include("staff_dashboard.urls")),
    path('', include('homepage.urls')),
    path("accounts/", include("accounts.urls")),
    path("captcha/", include("captcha.urls")),
    path("newegg/", include("newegg_app.urls")),
    path("wallet/", include("wallet.urls")),
    path("order/", include("order.urls")),
    path("orders/", include("orders.urls")),
    path("cart/", include("cart.urls")),
    path('seller-wallet/', include('seller_wallet.urls')),
    path("notifications/", include("notifications.urls")),
    path('i18n/', include('django.conf.urls.i18n')),




]

handler400 = "homepage.views.error_400"
handler403 = "homepage.views.error_403"
handler404 = "homepage.views.error_404"
handler500 = "homepage.views.error_500"
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
