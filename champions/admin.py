from django.contrib import admin

from .models import Champion, Category, Tag

admin.site.register(Champion)
admin.site.register(Category)
admin.site.register(Tag)
