from django import forms
from .models import Exchange

class ExchangeForm(forms.ModelForm):
    class Meta:
        model = Exchange
        fields = ('offer','requester','requester_seed','offered_quantity','requested_quantity','status')
        widgets = {name:forms.TextInput(attrs={'class':'form-control'}) for name in ('requester','status')}

    def clean(self):
        data=super().clean()
        offer=data.get('offer')
        seed=data.get('requester_seed')
        count=data.get('offered_quantity')
        requested=data.get('requested_quantity')
        if offer and offer.status != 'open' and not self.instance.pk:
            self.add_error('offer','Для нового обмена выберите активное предложение.')
        if offer and count and count > offer.quantity:
            self.add_error('offered_quantity','Количество превышает объём предложения.')
        if seed and requested and requested > seed.quantity:
            self.add_error('requested_quantity','Количество превышает запас встречной партии.')
        if offer and seed and offer.seed_id == seed.pk:
            self.add_error('requester_seed','Для обмена нужна другая партия семян.')
        return data
