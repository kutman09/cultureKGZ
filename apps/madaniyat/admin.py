from django.contrib import admin

from .models import MadaniyatCategory, MadaniyatItem


class MadaniyatItemInline(admin.TabularInline):
    model = MadaniyatItem
    extra = 1
    prepopulated_fields = {"slug": ("title",)}
    show_change_link = True


@admin.register(MadaniyatCategory)
class MadaniyatCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "slug")
    list_editable = ("order",)
    search_fields = ("name", "slug", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [MadaniyatItemInline]


@admin.register(MadaniyatItem)
class MadaniyatItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "slug")
    list_filter = ("category",)
    search_fields = ("title", "short_description")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("category",)
