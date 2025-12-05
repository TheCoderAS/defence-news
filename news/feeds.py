"""
RSS Feed configuration for SEO and news distribution
"""
from django.contrib.syndication.views import Feed
from django.urls import reverse
from django.utils.feedgenerator import Atom1Feed
from .models import Article, Category


class LatestArticlesFeed(Feed):
    """RSS feed for latest articles."""
    title = "World Defence News"
    link = "/"
    description = "Latest defence, military, and security news from around the world."
    language = "en-us"
    author_name = "World Defence News"
    feed_copyright = "Copyright (c) World Defence News. All rights reserved."
    
    def items(self):
        return Article.objects.select_related('source', 'category').order_by('-published_at')[:50]
    
    def item_title(self, item):
        return item.title
    
    def item_description(self, item):
        return item.summary or item.full_text[:500] if item.full_text else ''
    
    def item_link(self, item):
        return item.get_absolute_url()
    
    def item_pubdate(self, item):
        return item.published_at
    
    def item_updateddate(self, item):
        return item.updated_at or item.published_at
    
    def item_author_name(self, item):
        return item.source.name if item.source else "World Defence News"
    
    def item_categories(self, item):
        categories = []
        if item.category:
            categories.append(item.category.name)
        return categories
    
    def item_enclosures(self, item):
        """Add image enclosure if available."""
        from django.utils.feedgenerator import Enclosure
        if item.image_url:
            return [Enclosure(item.image_url, "0", "image/jpeg")]
        return []


class LatestArticlesAtomFeed(LatestArticlesFeed):
    """Atom feed for latest articles."""
    feed_type = Atom1Feed
    subtitle = LatestArticlesFeed.description


class CategoryFeed(Feed):
    """RSS feed for articles in a specific category."""
    
    def get_object(self, request, slug):
        return Category.objects.get(slug=slug)
    
    def title(self, obj):
        return f"World Defence News - {obj.name}"
    
    def link(self, obj):
        return obj.get_absolute_url()
    
    def description(self, obj):
        return obj.description or f"Latest {obj.name} news from World Defence News"
    
    def items(self, obj):
        return Article.objects.filter(category=obj).select_related('source').order_by('-published_at')[:30]
    
    def item_title(self, item):
        return item.title
    
    def item_description(self, item):
        return item.summary or item.full_text[:500] if item.full_text else ''
    
    def item_link(self, item):
        return item.get_absolute_url()
    
    def item_pubdate(self, item):
        return item.published_at
    
    def item_author_name(self, item):
        return item.source.name if item.source else "World Defence News"
