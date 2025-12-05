"""
Sitemap configuration for SEO
"""
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.db import models
from django.utils import timezone
from datetime import timedelta
from .models import Article, Category


class ArticleSitemap(Sitemap):
    """Sitemap for articles - optimized for search engines."""
    changefreq = 'daily'
    priority = 0.9
    limit = 1000  # Limit per sitemap file for better performance
    
    def items(self):
        return Article.objects.select_related('category', 'source').order_by('-published_at')
    
    def lastmod(self, obj):
        return obj.updated_at or obj.published_at
    
    def location(self, obj):
        return obj.get_absolute_url()
    
    def priority(self, obj):
        """Higher priority for featured and recent articles."""
        if obj.is_featured:
            return 1.0
        # Recent articles (within 7 days) get higher priority
        if obj.published_at and obj.published_at > timezone.now() - timedelta(days=7):
            return 0.95
        return 0.8


class NewsSitemap(Sitemap):
    """
    Google News Sitemap - for articles published in the last 2 days.
    Google News requires articles to be recent (within 2 days).
    """
    changefreq = 'always'
    priority = 1.0
    
    def items(self):
        # Google News only indexes articles from the last 2 days
        two_days_ago = timezone.now() - timedelta(days=2)
        return Article.objects.filter(
            published_at__gte=two_days_ago
        ).select_related('category', 'source').order_by('-published_at')[:1000]
    
    def lastmod(self, obj):
        return obj.updated_at or obj.published_at
    
    def location(self, obj):
        return obj.get_absolute_url()


class CategorySitemap(Sitemap):
    """Sitemap for categories."""
    changefreq = 'daily'
    priority = 0.7
    
    def items(self):
        return Category.objects.annotate(
            article_count=models.Count('articles')
        ).filter(article_count__gt=0).order_by('-article_count')
    
    def lastmod(self, obj):
        """Return the latest article update time for this category."""
        latest_article = obj.articles.order_by('-updated_at').first()
        if latest_article:
            return latest_article.updated_at or latest_article.published_at
        return None
    
    def location(self, obj):
        return obj.get_absolute_url()


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages."""
    changefreq = 'weekly'
    priority = 0.5
    
    def items(self):
        return ['homepage', 'search', 'rss_feed']
    
    def location(self, item):
        return reverse(item)

