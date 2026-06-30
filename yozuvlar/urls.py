from django.urls import path
from . import views

urlpatterns = [
    path("yozuvlar/", views.yozuvlar_royxati, name="yozuvlar"),
    path("mualliflar/", views.mualliflar_royxati, name="mualliflar"),
]