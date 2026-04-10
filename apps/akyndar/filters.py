import django_filters

from .models import Akyn, Chygarma


class AkynFilter(django_filters.FilterSet):
    birth_year = django_filters.NumberFilter(field_name="birth_year")
    name = django_filters.CharFilter(field_name="name", lookup_expr="icontains")

    class Meta:
        model = Akyn
        fields = ["birth_year", "name"]


class ChygarmaFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    year = django_filters.NumberFilter(field_name="year")
    genre = django_filters.CharFilter(field_name="genre", lookup_expr="icontains")

    class Meta:
        model = Chygarma
        fields = ["title", "year", "genre"]
