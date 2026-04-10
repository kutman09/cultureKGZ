from django.contrib import admin

from .models import Akyn, Chygarma


class ChygarmaInline(admin.TabularInline):
    model = Chygarma
    extra = 1
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Akyn)
class AkynAdmin(admin.ModelAdmin):
    list_display = ("name", "birth_year", "death_year", "is_featured", "created_at")
    list_filter = ("is_featured", "birth_year")
    search_fields = ("name", "short_bio")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at",)
    inlines = [ChygarmaInline]


@admin.register(Chygarma)
class ChygarmaAdmin(admin.ModelAdmin):
    list_display = ("title", "akyn", "year", "genre")
    list_filter = ("year", "genre", "akyn")
    search_fields = ("title", "content")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("akyn",)
