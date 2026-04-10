from django.contrib import admin

from .models import Kitep


@admin.register(Kitep)
class KitepAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "author_name_free", "year", "genre", "is_featured")
    list_filter = ("is_featured", "year", "genre", "author")
    search_fields = ("title", "short_description", "author_name_free")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("author",)
