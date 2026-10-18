from django.urls import path
from . import views

urlpatterns = [
    path('', views.seed_list, name='seeds'),
    path('<int:seed_id>/', views.seed_detail, name='seed_detail'),
]
