from django.contrib import admin
from .models import Article

admin.site.register(Article)

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'date_creation')
    search_fields = ('titre',)

# admin.site.register(Article, ArticleAdmin)
# pyhon manage.py runserver
