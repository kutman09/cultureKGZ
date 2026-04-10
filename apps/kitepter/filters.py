import django_filters

from .models import Kitep


class KitepFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    year = django_filters.NumberFilter(field_name="year")
    genre = django_filters.CharFilter(field_name="genre", lookup_expr="icontains")
    author_name_free = django_filters.CharFilter(
        field_name="author_name_free",
        lookup_expr="icontains",
    )

    class Meta:
        model = Kitep
        fields = ["title", "year", "genre", "author_name_free"]
