from django.contrib import admin

from .models import Epos, EposHero


class EposHeroInline(admin.TabularInline):
    model = EposHero
    fk_name = "epos"
    extra = 0
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Epos)
class EposAdmin(admin.ModelAdmin):
    list_display = ("title", "year_approx", "is_featured")
    list_filter = ("is_featured",)
    search_fields = ("title", "short_description")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("related_heroes",)
    inlines = [EposHeroInline]


@admin.register(EposHero)
class EposHeroAdmin(admin.ModelAdmin):
    list_display = ("name", "epos")
    list_filter = ("epos",)
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    autocomplete_fields = ("epos",)
