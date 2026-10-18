from django.urls import path
from . import views

urlpatterns = [
    path('', views.offer_list, name='offers'),
    path('<int:offer_id>/', views.offer_detail, name='offer_detail'),
]
