"""
Sports app models for storing article data.
"""

from django.db import models

class Article(models.Model):
    """Model for storing sports articles retrieved from CNN"""
    
    title = models.CharField(max_length=500, db_index=True)
    link = models.URLField(unique=True)
    publication_date = models.DateTimeField(db_index=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-publication_date']
        verbose_name = 'Sports Article'
        verbose_name_plural = 'Sports Articles'
        indexes = [
            models.Index(fields=['-publication_date']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return self.title
