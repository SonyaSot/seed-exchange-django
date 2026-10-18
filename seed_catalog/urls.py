from django.urls import path
from . import views

app_name = 'seed_catalog'
urlpatterns = [
    path('', views.seed_list, name='list'),
    path('<int:seed_id>/', views.seed_detail, name='detail'),
]
