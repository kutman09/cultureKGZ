from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .filters import MadaniyatItemFilter
from .models import MadaniyatCategory, MadaniyatItem


class MadaniyatCategoryListView(ListView):
    model = MadaniyatCategory
    template_name = "madaniyat/categories.html"
    context_object_name = "categories"


class MadaniyatItemListView(ListView):
    model = MadaniyatItem
    template_name = "madaniyat/item_list.html"
    context_object_name = "items"
    paginate_by = 12

    def get_queryset(self):
        self.category = get_object_or_404(
            MadaniyatCategory,
            slug=self.kwargs["category_slug"],
        )
        queryset = MadaniyatItem.objects.filter(category=self.category)
        self.filterset = MadaniyatItemFilter(self.request.GET, queryset=queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = self.category
        context["filterset"] = self.filterset
        return context


class MadaniyatItemDetailView(DetailView):
    model = MadaniyatItem
    template_name = "madaniyat/item_detail.html"
    context_object_name = "object"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        self.category = get_object_or_404(
            MadaniyatCategory,
            slug=self.kwargs["category_slug"],
        )
        return MadaniyatItem.objects.filter(category=self.category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = self.category
        return context
