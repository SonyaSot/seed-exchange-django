"""ПР13: классовые представления каталога семян и форм."""
from django.contrib import messages
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .forms import SeedForm, SeedFilterForm
from .mixins import DataMixin
from .models import Seed

SORT_FIELDS = {'crop':'crop','quantity':'-quantity','year':'-harvest_year'}

class SeedListView(DataMixin, ListView):
    model = Seed
    template_name = 'seed_catalog/seed_list.html'
    context_object_name = 'seeds'
    page_title = 'Каталог семян'
    def get_queryset(self):
        self.filter_form = SeedFilterForm(self.request.GET)
        queryset = Seed.objects.all()
        if not self.filter_form.is_valid():
            return queryset.none()
        data = self.filter_form.cleaned_data
        crop = data.get('crop')
        if crop:
            queryset = queryset.filter(Q(crop__icontains=crop)|Q(variety__icontains=crop))
        if data.get('owner'):
            queryset = queryset.filter(owner__icontains=data['owner'])
        if data.get('min_quantity') is not None:
            queryset = queryset.filter(quantity__gte=data['min_quantity'])
        sorting = SORT_FIELDS.get(data.get('sort') or 'crop', 'crop')
        return queryset.order_by(sorting, 'pk')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        data = self.filter_form.cleaned_data if self.filter_form.is_valid() else {}
        context.update(form=self.filter_form, crop=data.get('crop',''),
                       owner=data.get('owner',''),sort=data.get('sort') or 'crop')
        return context

class SeedDetailView(DataMixin, DetailView):
    model = Seed
    pk_url_kwarg = 'seed_id'
    template_name = 'seed_catalog/seed_detail.html'
    context_object_name = 'seed'
    page_title = 'Партия семян'

class SeedCreateView(DataMixin, CreateView):
    model = Seed
    form_class = SeedForm
    template_name = 'seed_catalog/seed_form.html'
    page_title = 'Добавить партию семян'
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['title']=self.page_title
        return context

class SeedUpdateView(DataMixin, UpdateView):
    model = Seed
    pk_url_kwarg = 'seed_id'
    form_class = SeedForm
    template_name = 'seed_catalog/seed_form.html'
    page_title = 'Редактировать партию семян'
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['title']=self.page_title
        return context

@require_POST
def seed_delete(request, seed_id):
    seed = get_object_or_404(Seed, pk=seed_id)
    if seed.offers.exists() or seed.requested_exchanges.exists():
        messages.error(request, 'Нельзя удалить связанную с обменом партию семян.')
    else:
        seed.delete()
    return redirect('seed_catalog:list')
