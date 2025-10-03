from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect
from phones.views import show_catalog, show_product

urlpatterns = [
    path('admin/', admin.site.urls),
    path('catalog/', show_catalog, name='show_catalog'),
    path('catalog/<slug:slug>/', show_product, name='show_product'),
    path('', lambda request: redirect('show_catalog')),  # перенаправляем / на /catalog/
]
