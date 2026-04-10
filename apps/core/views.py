import random

from django.db.models import Case, IntegerField, Q, Value, When
from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView

from apps.akyndar.models import Akyn
from apps.epostor.models import Epos
from apps.kitepter.models import Kitep
from apps.madaniyat.models import MadaniyatCategory, MadaniyatItem


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["featured_akyndar"] = Akyn.objects.filter(is_featured=True)[:4]
        ctx["featured_epos"] = (
            Epos.objects.annotate(
                _sort=Case(
                    When(is_featured=True, then=Value(0)),
                    default=Value(1),
                    output_field=IntegerField(),
                ),
            )
            .order_by("_sort", "title")[:3]
        )
        ctx["featured_kitep"] = Kitep.objects.filter(is_featured=True)[:4]
        ctx["madaniyat_categories"] = MadaniyatCategory.objects.all()
        items = list(MadaniyatItem.objects.all())
        ctx["random_madaniyat"] = random.choice(items) if items else None
        return ctx


class SearchView(View):
    template_name = "core/search_results.html"

    def get(self, request):
        query = request.GET.get("q", "").strip()
        akyndar = Akyn.objects.filter(name__icontains=query) if query else Akyn.objects.none()
        epostor = Epos.objects.filter(title__icontains=query) if query else Epos.objects.none()
        kitepter = Kitep.objects.filter(title__icontains=query) if query else Kitep.objects.none()
        madaniyat = (
            MadaniyatItem.objects.filter(title__icontains=query)
            if query
            else MadaniyatItem.objects.none()
        )
        if query:
            kitepter = kitepter | Kitep.objects.filter(
                Q(author_name_free__icontains=query)
                | Q(author__name__icontains=query)
            )
            kitepter = kitepter.distinct()
        return render(
            request,
            self.template_name,
            {
                "query": query,
                "akyndar": akyndar,
                "epostor": epostor,
                "kitepter": kitepter,
                "madaniyat": madaniyat,
            },
        )
