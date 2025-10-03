from django.urls import path
from . import views

urlpatterns = [
    path('catalog/', views.show_catalog, name='show_catalog'),
    path('catalog/<slug:slug>/', views.show_product, name='show_product'),
]
