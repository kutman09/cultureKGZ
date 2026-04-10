from django.urls import path

from . import views

app_name = "kitepter"

urlpatterns = [
    path("", views.KitepListView.as_view(), name="list"),
    path("<slug:slug>/", views.KitepDetailView.as_view(), name="detail"),
]
