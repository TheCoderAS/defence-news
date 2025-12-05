"""
Context processors for news app
"""
from django.db.models import Count
from django.conf import settings
from .models import Category


def categories(request):
    """Add categories to context."""
    # Get all categories with article count annotation
    # Ordered by article count (most popular first), then by name
    all_categories = Category.objects.annotate(
        article_count=Count('articles')
    ).order_by('-article_count', 'name')[:20]
    
    return {
        'categories': all_categories
    }


def site_settings(request):
    """Add site-wide settings to context including Google Analytics."""
    return {
        'GOOGLE_ANALYTICS_ID': getattr(settings, 'GOOGLE_ANALYTICS_ID', ''),
        'GOOGLE_ANALYTICS_ENABLED': getattr(settings, 'GOOGLE_ANALYTICS_ENABLED', False),
    }

