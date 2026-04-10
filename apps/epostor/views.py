from django.views.generic import DetailView, ListView

from .filters import EposFilter
from .models import Epos


class EposListView(ListView):
    model = Epos
    template_name = "epostor/list.html"
    context_object_name = "epostor"
    paginate_by = 12

    def get_queryset(self):
        queryset = Epos.objects.all()
        self.filterset = EposFilter(self.request.GET, queryset=queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filterset"] = self.filterset
        return context


class EposDetailView(DetailView):
    model = Epos
    template_name = "epostor/detail.html"
    context_object_name = "object"
    slug_url_kwarg = "slug"
