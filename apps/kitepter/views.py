from django.views.generic import DetailView, ListView

from .filters import KitepFilter
from .models import Kitep


class KitepListView(ListView):
    model = Kitep
    template_name = "kitepter/list.html"
    context_object_name = "kitepter"
    paginate_by = 12

    def get_queryset(self):
        queryset = Kitep.objects.all()
        self.filterset = KitepFilter(self.request.GET, queryset=queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filterset"] = self.filterset
        return context


class KitepDetailView(DetailView):
    model = Kitep
    template_name = "kitepter/detail.html"
    context_object_name = "object"
    slug_url_kwarg = "slug"
