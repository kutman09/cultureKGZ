from django.urls import path

from . import views

app_name = "akyndar"

urlpatterns = [
    path("", views.AkynListView.as_view(), name="list"),
    path("<slug:slug>/", views.AkynDetailView.as_view(), name="detail"),
    path(
        "<slug:akyn_slug>/chygarmalar/",
        views.ChygarmaListView.as_view(),
        name="chygarma_list",
    ),
    path(
        "<slug:akyn_slug>/chygarmalar/<slug:slug>/",
        views.ChygarmaDetailView.as_view(),
        name="chygarma_detail",
    ),
]
