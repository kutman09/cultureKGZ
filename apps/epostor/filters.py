import django_filters

from .models import Epos


class EposFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    year_approx = django_filters.CharFilter(
        field_name="year_approx",
        lookup_expr="icontains",
    )

    class Meta:
        model = Epos
        fields = ["title", "year_approx"]
