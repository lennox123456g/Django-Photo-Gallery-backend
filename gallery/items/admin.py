from django.contrib import admin
from .models import Item, Photo


# Register your models here.

from django.contrib import admin
from .models import Item, Photo

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['item', 'image', 'thumbnail']
