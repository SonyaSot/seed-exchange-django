from django.urls import path
from . import views
app_name='trade_offers'
urlpatterns=[
    path('',views.OfferListView.as_view(),name='list'),
    path('create/',views.OfferCreateView.as_view(),name='create'),
    path('<int:offer_id>/edit/',views.OfferUpdateView.as_view(),name='edit'),
    path('<int:offer_id>/close/',views.offer_close,name='close'),
    path('<int:offer_id>/',views.OfferDetailView.as_view(),name='detail'),
]
