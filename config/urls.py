from django.contrib import admin
from django.urls import path

from recados import views

urlpatterns = [
    path("", views.inicio),
    path("admin/", admin.site.urls),
    path("api/recados/", views.lista),
    path("api/recados/<int:id>/like/", views.like),
]