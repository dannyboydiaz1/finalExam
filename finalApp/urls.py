from . import views
from django.urls import path

urlpatterns = [
    path("", views.index, name="index"),
    path("random/", views.random, name="random"),
    path("submission/", views.submission, name="submission"),
]