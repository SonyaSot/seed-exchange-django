from django.urls import path
from . import views

app_name = 'trade_offers'
urlpatterns = [
    path('', views.offer_list, name='list'),
    path('<int:offer_id>/', views.offer_detail, name='detail'),
]
