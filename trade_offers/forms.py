from django import forms
from django.core.exceptions import ValidationError
from .models import Offer

class OfferForm(forms.ModelForm):
    class Meta:
        model = Offer
        fields = ('seed','quantity','wanted_crop','status')
        widgets = {'seed':forms.Select(attrs={'class':'form-select'}),
                   'quantity':forms.NumberInput(attrs={'class':'form-control','min':'1'}),
                   'wanted_crop':forms.TextInput(attrs={'class':'form-control'}),
                   'status':forms.Select(attrs={'class':'form-select'})}

    def clean(self):
        data=super().clean()
        seed=data.get('seed')
        quantity=data.get('quantity')
        if seed and quantity is not None and (quantity <= 0 or quantity > seed.quantity):
            self.add_error('quantity',f'Количество должно быть от 1 до {seed.quantity}.')
        return data
