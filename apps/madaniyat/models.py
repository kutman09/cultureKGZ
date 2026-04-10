from urllib.parse import quote

from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse


class MadaniyatCategory(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    icon = models.ImageField(upload_to="madaniyat/categories/", blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Маданият категориясы"
        verbose_name_plural = "Маданият категориялары"

    def __str__(self):
        return self.name

    def get_icon_url(self):
        if self.icon:
            return self.icon.url
        label = quote(self.name[:24])
        return f"https://placehold.co/200x200/e8ddd0/8b1a1a?text={label}"


class MadaniyatItem(models.Model):
    category = models.ForeignKey(
        MadaniyatCategory,
        on_delete=models.CASCADE,
        related_name="items",
    )
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    full_description = RichTextField()
    photo = models.ImageField(upload_to="madaniyat/items/", blank=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "Маданият материалы"
        verbose_name_plural = "Маданият материалдары"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse(
            "madaniyat:item_detail",
            kwargs={"category_slug": self.category.slug, "slug": self.slug},
        )

    def get_photo_url(self):
        if self.photo:
            return self.photo.url
        label = quote(self.title[:36])
        return f"https://placehold.co/600x400/e8ddd0/8b1a1a?text={label}"
