"""ПР13: классовые представления каталога семян и форм."""
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .forms import SeedForm, SeedFilterForm, SeedCommentForm
from .mixins import DataMixin
from .models import Seed, SeedComment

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
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['comments']=self.object.comments.select_related('author')
        context['comment_form']=SeedCommentForm()
        return context

class SeedCreateView(LoginRequiredMixin, DataMixin, CreateView):
    model = Seed
    form_class = SeedForm
    template_name = 'seed_catalog/seed_form.html'
    page_title = 'Добавить партию семян'
    def form_valid(self, form):
        form.instance.owner_user = self.request.user
        form.instance.owner = self.request.user.username
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['title']=self.page_title
        return context

class SeedUpdateView(LoginRequiredMixin, DataMixin, UpdateView):
    model = Seed
    pk_url_kwarg = 'seed_id'
    form_class = SeedForm
    template_name = 'seed_catalog/seed_form.html'
    page_title = 'Редактировать партию семян'
    def get_queryset(self):
        return Seed.objects.filter(owner_user=self.request.user)
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['title']=self.page_title
        return context

@login_required
@require_POST
def seed_delete(request, seed_id):
    seed = get_object_or_404(Seed, pk=seed_id, owner_user=request.user)
    if seed.offers.exists() or seed.requested_exchanges.exists():
        messages.error(request, 'Нельзя удалить связанную с обменом партию семян.')
    else:
        seed.delete()
    return redirect('seed_catalog:list')


@login_required
@require_POST
def add_comment(request, seed_id):
    seed=get_object_or_404(Seed,pk=seed_id)
    form=SeedCommentForm(request.POST)
    if form.is_valid():
        comment=form.save(commit=False)
        comment.seed=seed
        comment.author=request.user
        comment.save()
    return redirect('seed_catalog:detail',seed_id=seed.pk)
 