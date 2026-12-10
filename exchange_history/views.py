from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from seed_catalog.models import Seed
from django.views.generic import ListView, DetailView
from .models import Exchange
from .forms import ExchangeForm
class ExchangeListView(ListView):
    model=Exchange
    template_name='exchange_history/exchange_list.html'
    context_object_name='exchanges'
    def get_queryset(self):
        return Exchange.objects.select_related('offer__seed','requester_seed')
class ExchangeDetailView(DetailView):
    model=Exchange
    pk_url_kwarg='exchange_id'
    template_name='exchange_history/exchange_detail.html'
    context_object_name='exchange'
@login_required
def exchange_create(request):
    form=ExchangeForm(request.POST or None)
    form.fields['requester_seed'].queryset=Seed.objects.filter(owner_user=request.user)
    if request.method=='POST' and form.is_valid():
        obj=form.save(commit=False)
        obj.requester=request.user.username
        obj.ratio=round(obj.offered_quantity/obj.requested_quantity,2) if obj.requested_quantity else 0
        obj.save()
        return redirect('exchange_history:list')
    return render(request,'exchange_history/exchange_form.html',{'form':form})
