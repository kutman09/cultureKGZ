from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse


class Kitep(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True)
    author = models.ForeignKey(
        "akyndar.Akyn",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="kiteptar",
    )
    author_name_free = models.CharField(max_length=200, blank=True)
    year = models.IntegerField()
    short_description = models.TextField()
    full_description = RichTextField()
    cover = models.ImageField(upload_to="kitepter/", blank=True)
    genre = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-year", "title"]
        verbose_name = "Китеп"
        verbose_name_plural = "Китептер"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("kitepter:detail", kwargs={"slug": self.slug})

    def get_cover_url(self):
        if self.cover:
            return self.cover.url
        return "/static/images/placeholders/kitep_placeholder.jpg"

    def display_author(self):
        if self.author:
            return self.author.name
        return self.author_name_free or "Белгисиз автор"
