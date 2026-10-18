from django.urls import path
from . import views

urlpatterns = [
    path('', views.exchange_list, name='exchanges'),
    path('<int:exchange_id>/', views.exchange_detail,
         name='exchange_detail'),
]
