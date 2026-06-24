from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path("private-links/", views.private_links, name="private_links" ),

    path('death-zone', views.secure_links_login, name='private_login'),

]