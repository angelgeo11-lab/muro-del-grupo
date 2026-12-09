from django.contrib import admin
from django.urls import path

from recados import views

urlpatterns = [ 
    path("", views.inicio), 
    path("admin/", admin.site.urls), 
]