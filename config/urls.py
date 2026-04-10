from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("akyndar/", include("apps.akyndar.urls", namespace="akyndar")),
    path("epostor/", include("apps.epostor.urls", namespace="epostor")),
    path("kitepter/", include("apps.kitepter.urls", namespace="kitepter")),
    path("madaniyat/", include("apps.madaniyat.urls", namespace="madaniyat")),
    path("accounts/", include("allauth.urls")),
    path("ckeditor/", include("ckeditor_uploader.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
