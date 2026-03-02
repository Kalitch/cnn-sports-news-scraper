"""
Django REST Framework serializers for the sports app.
"""

from rest_framework import serializers
from .models import Article
from django.core.validators import URLValidator


class ArticleSerializer(serializers.ModelSerializer):
    """Serializer for Article model"""
    
    class Meta:
        model = Article
        fields = ('title', 'link', 'publication_date')
    
    def validate_link(self, value):
        """Validate that link is a valid URL"""
        validator = URLValidator()
        try:
            validator(value)
        except serializers.ValidationError:
            raise serializers.ValidationError("Invalid URL format")
        return value


class SportsArticleSerializer(serializers.Serializer):
    """Serializer for dynamically fetched sports articles from scraper"""
    
    title = serializers.CharField(max_length=500)
    link = serializers.URLField()
    publication_date = serializers.DateTimeField()
    # optional image URL scraped from article card
    image_url = serializers.URLField(required=False, allow_null=True)
    
    def validate_title(self, value):
        """Ensure title is not empty"""
        if not value or not value.strip():
            raise serializers.ValidationError("Title cannot be empty")
        return value.strip()
    
    def validate_link(self, value):
        """Ensure link is valid"""
        if not value or not value.strip():
            raise serializers.ValidationError("Link cannot be empty")
        return value.strip()
