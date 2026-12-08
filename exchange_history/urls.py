from django.urls import path
from . import views
app_name='exchange_history'
urlpatterns=[
    path('',views.ExchangeListView.as_view(),name='list'),
    path('create/',views.exchange_create,name='create'),
    path('<int:exchange_id>/',views.ExchangeDetailView.as_view(),name='detail'),
]
