from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .filters import AkynFilter, ChygarmaFilter
from .models import Akyn, Chygarma


class AkynListView(ListView):
    model = Akyn
    template_name = "akyndar/list.html"
    context_object_name = "akyndar"
    paginate_by = 12

    def get_queryset(self):
        queryset = Akyn.objects.all()
        self.filterset = AkynFilter(self.request.GET, queryset=queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filterset"] = self.filterset
        return context


class AkynDetailView(DetailView):
    model = Akyn
    template_name = "akyndar/detail.html"
    context_object_name = "object"
    slug_url_kwarg = "slug"


class ChygarmaListView(ListView):
    model = Chygarma
    template_name = "akyndar/chygarma_list.html"
    context_object_name = "chygarmalar"
    paginate_by = 12

    def get_queryset(self):
        self.akyn = get_object_or_404(Akyn, slug=self.kwargs["akyn_slug"])
        queryset = Chygarma.objects.filter(akyn=self.akyn)
        self.filterset = ChygarmaFilter(self.request.GET, queryset=queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["akyn"] = self.akyn
        context["filterset"] = self.filterset
        return context


class ChygarmaDetailView(DetailView):
    model = Chygarma
    template_name = "akyndar/chygarma_detail.html"
    context_object_name = "object"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        self.akyn = get_object_or_404(Akyn, slug=self.kwargs["akyn_slug"])
        return Chygarma.objects.filter(akyn=self.akyn)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["akyn"] = self.akyn
        return context
