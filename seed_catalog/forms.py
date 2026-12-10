"""ПР11. GET-поиск и ModelForm для создания и редактирования семян."""
from django import forms
from django.core.exceptions import ValidationError
from .models import Seed

class SeedFilterForm(forms.Form):
    crop = forms.CharField(label='Культура или сорт', max_length=100, required=False,
                           widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Например, Томат'}))
    owner = forms.CharField(label='Владелец', max_length=100, required=False,
                            widget=forms.TextInput(attrs={'class':'form-control'}))
    min_quantity = forms.IntegerField(label='Минимальное количество', min_value=0, required=False,
                                      widget=forms.NumberInput(attrs={'class':'form-control','min':'0'}))
    sort = forms.ChoiceField(label='Сортировка', required=False,
                             choices=[('crop','Культура'),('quantity','Количество'),('year','Год урожая')],
                             widget=forms.Select(attrs={'class':'form-select'}))

class SeedForm(forms.ModelForm):
    class Meta:
        model = Seed
        fields = ('crop','variety','quantity','harvest_year','image')
        widgets = {
            'owner':forms.TextInput(attrs={'class':'form-control'}),
            'crop':forms.TextInput(attrs={'class':'form-control'}),
            'variety':forms.TextInput(attrs={'class':'form-control'}),
            'quantity':forms.NumberInput(attrs={'class':'form-control','min':'0'}),
            'harvest_year':forms.NumberInput(attrs={'class':'form-control','min':'1900'}),
            'image':forms.ClearableFileInput(attrs={'class':'form-control','accept':'image/*'}),
        }
        help_texts={'quantity':'Введите количество не меньше нуля.',
                    'image':'Необязательное изображение партии семян.'}

    def clean_harvest_year(self):
        year=self.cleaned_data['harvest_year']
        if year < 1900 or year > 2100:
            raise ValidationError('Укажите год урожая от 1900 до 2100.')
        return year

    def clean(self):
        data=super().clean()
        if data.get('owner') and data.get('crop') and data.get('owner').strip().lower() == data.get('crop').strip().lower():
            self.add_error('crop','Культура не должна совпадать с именем владельца.')
        return data


class SeedCommentForm(forms.ModelForm):
    class Meta:
        from .models import SeedComment
        model = SeedComment
        fields = ('text',)
        widgets = {'text':forms.Textarea(attrs={'class':'form-control','rows':3})}
 