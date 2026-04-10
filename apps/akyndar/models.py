from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse
from slugify import slugify


class Akyn(models.Model):
    name = models.CharField(max_length=200, verbose_name="Аты-жөнү")
    slug = models.SlugField(unique=True)
    birth_year = models.IntegerField()
    death_year = models.IntegerField(null=True, blank=True)
    short_bio = models.TextField(verbose_name="Кыскача маалымат")
    full_bio = RichTextField(verbose_name="Толук жашоосу жана чыгармачылыгы")
    photo = models.ImageField(upload_to="akyndar/", blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Акын"
        verbose_name_plural = "Акындар"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name)
            slug = base
            n = 1
            while Akyn.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("akyndar:detail", kwargs={"slug": self.slug})

    def get_photo_url(self):
        if self.photo:
            return self.photo.url
        return "/static/images/placeholders/akyn_placeholder.jpg"

    def life_span(self):
        if self.death_year:
            return f"{self.birth_year} — {self.death_year}"
        return str(self.birth_year)


class Chygarma(models.Model):
    akyn = models.ForeignKey(
        Akyn,
        on_delete=models.CASCADE,
        related_name="chygarmalar",
    )
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True)
    year = models.IntegerField()
    content = RichTextField()
    genre = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["year"]
        verbose_name = "Чыгарма"
        verbose_name_plural = "Чыгармалар"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)
            slug = base
            n = 1
            while Chygarma.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse(
            "akyndar:chygarma_detail",
            kwargs={"akyn_slug": self.akyn.slug, "slug": self.slug},
        )
