from django.urls import path
from . import views

app_name = 'exchange_history'
urlpatterns = [
    path('', views.exchange_list, name='list'),
    path('<int:exchange_id>/', views.exchange_detail, name='detail'),
]
