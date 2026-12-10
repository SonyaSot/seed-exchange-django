from django.urls import path
from . import views, sql_views
app_name = 'seed_catalog'
urlpatterns = [
    path('', views.SeedListView.as_view(), name='list'),
    path('search/',sql_views.search,name='search'),
    path('stats/',sql_views.stats,name='stats'),
    path('create/',views.SeedCreateView.as_view(),name='create'),
    path('<int:seed_id>/comment/',views.add_comment,name='comment'),
    path('<int:seed_id>/edit/',views.SeedUpdateView.as_view(),name='edit'),
    path('<int:seed_id>/delete/',views.seed_delete,name='delete'),
    path('<int:seed_id>/',views.SeedDetailView.as_view(),name='detail'),
]
