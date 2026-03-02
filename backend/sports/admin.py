"""
Django admin configuration for the sports app.
"""

from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Admin interface for Article model"""
    
    list_display = ('title', 'publication_date', 'created_at')
    list_filter = ('publication_date', 'created_at')
    search_fields = ('title', 'link')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Article Information', {
            'fields': ('title', 'link', 'publication_date')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
