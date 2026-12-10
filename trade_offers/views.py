"""Классовые представления предложений и формы."""
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from seed_catalog.models import Seed
from django.shortcuts import get_object_or_404,redirect
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from .models import Offer
from .forms import OfferForm

class OfferListView(ListView):
    model = Offer
    template_name = 'trade_offers/offer_list.html'
    context_object_name = 'offers'
    def get_queryset(self):
        return Offer.objects.select_related('seed').order_by('pk')
class OfferDetailView(DetailView):
    model = Offer
    pk_url_kwarg = 'offer_id'
    def get_queryset(self):
        return Offer.objects.filter(seed__owner_user=self.request.user)
    def get_form(self,form_class=None):
        form=super().get_form(form_class)
        form.fields['seed'].queryset=Seed.objects.filter(owner_user=self.request.user)
        return form
    template_name = 'trade_offers/offer_detail.html'
    context_object_name = 'offer'
class OfferCreateView(LoginRequiredMixin, CreateView):
    model = Offer
    form_class = OfferForm
    template_name = 'trade_offers/offer_form.html'
    success_url = reverse_lazy('trade_offers:list')
    def get_form(self,form_class=None):
        form=super().get_form(form_class)
        form.fields['seed'].queryset=Seed.objects.filter(owner_user=self.request.user)
        return form
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['title']='Добавить предложение'
        return context
class OfferUpdateView(LoginRequiredMixin, UpdateView):
    model = Offer
    pk_url_kwarg = 'offer_id'
    def get_queryset(self):
        return Offer.objects.filter(seed__owner_user=self.request.user)
    def get_form(self,form_class=None):
        form=super().get_form(form_class)
        form.fields['seed'].queryset=Seed.objects.filter(owner_user=self.request.user)
        return form
    form_class = OfferForm
    template_name = 'trade_offers/offer_form.html'
    def get_success_url(self):
        return reverse_lazy('trade_offers:detail',kwargs={'offer_id':self.object.pk})
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['title']='Изменить предложение'
        return context
@login_required
@require_POST
def offer_close(request,offer_id):
    offer=get_object_or_404(Offer,pk=offer_id,seed__owner_user=request.user)
    offer.status='closed'
    offer.save(update_fields=['status'])
    messages.success(request,'Предложение закрыто.')
    return redirect('trade_offers:detail',offer_id=offer.pk)
