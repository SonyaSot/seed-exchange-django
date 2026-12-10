from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
class SignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model=User
        fields=('username','email','city')
class ProfileForm(forms.ModelForm):
    class Meta:
        model=User
        fields=('first_name','last_name','email','city','about')
        widgets={'about':forms.Textarea(attrs={'rows':3})}
