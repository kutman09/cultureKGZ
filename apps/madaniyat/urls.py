from django.urls import path

from . import views

app_name = "madaniyat"

urlpatterns = [
    path("", views.MadaniyatCategoryListView.as_view(), name="categories"),
    path(
        "<slug:category_slug>/",
        views.MadaniyatItemListView.as_view(),
        name="item_list",
    ),
    path(
        "<slug:category_slug>/<slug:slug>/",
        views.MadaniyatItemDetailView.as_view(),
        name="item_detail",
    ),
]
