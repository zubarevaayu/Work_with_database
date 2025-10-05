from django.contrib import admin

from phones.models import Phone

@admin.register(Phone)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'image', 'price', 'release_date', 'lte_exist', 'slug',]