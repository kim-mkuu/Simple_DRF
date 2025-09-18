from django.contrib import admin
from .models import Item

class ItemAdmin(admin.ModelAdmin):
    list_dispaly = ('id', 'name', 'created_at')

admin.site.register(Item)