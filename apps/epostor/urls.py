from django.urls import path

from . import views

app_name = "epostor"

urlpatterns = [
    path("", views.EposListView.as_view(), name="list"),
    path("<slug:slug>/", views.EposDetailView.as_view(), name="detail"),
]
