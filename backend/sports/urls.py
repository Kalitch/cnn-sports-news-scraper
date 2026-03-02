"""
URL configuration for the sports app.
"""

from django.urls import path
from . import views

app_name = 'sports'

urlpatterns = [
    path('today/', views.today_articles, name='today-articles'),
]
