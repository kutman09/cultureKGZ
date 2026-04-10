import django_filters

from .models import MadaniyatItem


class MadaniyatItemFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = MadaniyatItem
        fields = ["title"]
