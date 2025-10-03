from django.contrib import admin
from .models import Phone

@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'lte_exists', 'release_date')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
