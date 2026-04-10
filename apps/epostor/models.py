from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse


class Epos(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    full_description = RichTextField()
    photo = models.ImageField(upload_to="epostor/", blank=True)
    year_approx = models.CharField(max_length=100)
    is_featured = models.BooleanField(default=False)
    related_heroes = models.ManyToManyField(
        "EposHero",
        blank=True,
        related_name="linked_epics",
    )

    class Meta:
        ordering = ["title"]
        verbose_name = "Эпос"
        verbose_name_plural = "Эпостор"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("epostor:detail", kwargs={"slug": self.slug})

    def get_photo_url(self):
        if self.photo:
            return self.photo.url
        return "/static/images/placeholders/epos_placeholder.jpg"


class EposHero(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = RichTextField()
    epos = models.ForeignKey(
        Epos,
        on_delete=models.CASCADE,
        related_name="heroes",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "Эпос каарманы"
        verbose_name_plural = "Эпос каармандары"

    def __str__(self):
        return self.name
