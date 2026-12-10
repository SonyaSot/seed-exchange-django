from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect,render
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import SignupForm,ProfileForm
from .models import User
class SignupView(CreateView):
    model=User
    form_class=SignupForm
    template_name='accounts/signup.html'
    success_url=reverse_lazy('accounts:profile')
    def form_valid(self,form):
        response=super().form_valid(form)
        login(self.request,self.object)
        return response
@login_required
def profile(request):
    form=ProfileForm(request.POST or None,instance=request.user)
    if request.method=='POST' and form.is_valid():
        form.save()
        return redirect('accounts:profile')
    return render(request,'accounts/profile.html',{'form':form,'my_seeds':request.user.seed_batches.order_by('-pk')})
