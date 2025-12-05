"""
Views for the news app
"""
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.utils import timezone

from .models import Article, Category, NewsSource


def homepage(request):
    """Homepage with latest articles in 3-column layout."""
    # Total count for "More News" button
    total_articles = Article.objects.count()
    
    # Left sidebar: Latest news (compact list, no images needed) - 15 articles
    latest_articles = Article.objects.select_related('source', 'category').order_by('-published_at')[:15]
    
    # Middle section: Latest news with images - 12 articles for 3-column grid
    middle_articles = Article.objects.select_related('source', 'category').order_by('-published_at')[15:27]
    
    # Right sidebar: Top/trending news (most viewed) - 15 articles
    top_articles = Article.objects.select_related('source', 'category').order_by('-view_count', '-published_at')[:15]
    
    # Featured articles (for breaking news banner if needed)
    featured = Article.objects.filter(is_featured=True).select_related('source', 'category')[:5]
    
    # Note: 'categories' is provided by context processor, don't override it here
    homepage_categories = Category.objects.annotate(
        article_count=Count('articles')
    ).filter(article_count__gt=0).order_by('-article_count')[:10]
    
    context = {
        'latest_articles': latest_articles,
        'middle_articles': middle_articles,
        'top_articles': top_articles,
        'total_articles': total_articles,
        'featured_articles': featured,
        'homepage_categories': homepage_categories,
        'page_title': 'World Defence News - Latest Military & Defense Updates',
        'meta_description': 'Stay updated with the latest world defence news, military updates, and geopolitical developments from trusted sources worldwide.',
    }
    
    return render(request, 'news/homepage.html', context)


def article_detail(request, slug):
    """Article detail page with 3-column layout."""
    article = get_object_or_404(Article.objects.select_related('source', 'category'), slug=slug)
    
    # Increment view count
    article.increment_view_count()
    
    # Related articles
    related = Article.objects.filter(
        category=article.category
    ).exclude(id=article.id).select_related('source', 'category')[:5]
    
    # Left sidebar: Latest news (compact list) - 15 articles
    latest_articles = Article.objects.select_related('source', 'category').exclude(id=article.id).order_by('-published_at')[:15]
    
    # Right sidebar: Top/trending news (most viewed) - 15 articles
    top_articles = Article.objects.select_related('source', 'category').exclude(id=article.id).order_by('-view_count', '-published_at')[:15]
    
    context = {
        'article': article,
        'related_articles': related,
        'latest_articles': latest_articles,
        'top_articles': top_articles,
        'page_title': article.title,
        'meta_description': article.summary[:160] if article.summary else '',
        'meta_image': article.image_url if article.image_url else '',
    }
    
    return render(request, 'news/article_detail.html', context)


def category_detail(request, slug):
    """Category page with 3-column layout."""
    category = get_object_or_404(Category, slug=slug)
    
    articles = Article.objects.filter(
        category=category
    ).select_related('source', 'category').order_by('-published_at')
    
    paginator = Paginator(articles, 12)  # 12 articles for 3-column grid
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Left sidebar: Latest news (compact list) - 15 articles from all categories
    latest_articles = Article.objects.select_related('source', 'category').order_by('-published_at')[:15]
    
    # Right sidebar: Top/trending news (most viewed) - 15 articles
    top_articles = Article.objects.select_related('source', 'category').order_by('-view_count', '-published_at')[:15]
    
    context = {
        'category': category,
        'articles': page_obj,
        'latest_articles': latest_articles,
        'top_articles': top_articles,
        'page_title': f'{category.name} - World Defence News',
        'meta_description': category.description or f'Latest {category.name} news and updates from world defence sources.',
    }
    
    return render(request, 'news/category_detail.html', context)


def country_news(request, country):
    """Country-specific news page."""
    articles = Article.objects.filter(
        Q(countries__icontains=country)
    ).select_related('source', 'category').order_by('-published_at')
    
    paginator = Paginator(articles, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    country_names = {
        'india': 'India',
        'china': 'China',
        'usa': 'United States',
        'us': 'United States',
        'russia': 'Russia',
        'israel': 'Israel',
        'uk': 'United Kingdom',
        'eu': 'European Union',
    }
    
    country_display = country_names.get(country.lower(), country.title())
    
    context = {
        'country': country_display,
        'country_slug': country.lower(),
        'articles': page_obj,
        'page_title': f'{country_display} Defence News - World Defence News',
        'meta_description': f'Latest defence and military news from {country_display}. Stay updated with {country_display} defence developments.',
    }
    
    return render(request, 'news/country_news.html', context)


def search(request):
    """Search page."""
    query = request.GET.get('q', '').strip()
    
    # Security: Limit query length to prevent DoS
    if len(query) > 200:
        query = query[:200]
    
    # Security: Escape special characters to prevent injection
    # Django ORM handles this, but we sanitize for display
    from django.utils.html import escape
    query_escaped = escape(query)
    
    if query:
        # Search mode: show all matching articles with pagination
        # Using Django ORM which protects against SQL injection
        articles = Article.objects.filter(
            Q(title__icontains=query) |
            Q(summary__icontains=query) |
            Q(full_text__icontains=query)
        ).select_related('source', 'category').order_by('-published_at')
        
        paginator = Paginator(articles, 20)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'query': query_escaped,  # Use escaped version for display
            'articles': page_obj,
            'page_title': f'Search: {query_escaped} - World Defence News',
            'meta_description': f'Search results for "{query_escaped}" in world defence news.',
        }
    else:
        # No query: show 5 latest articles
        articles = Article.objects.select_related('source', 'category').order_by('-published_at')[:5]
        
        context = {
            'query': '',
            'articles': articles,
            'page_title': 'Search - World Defence News',
            'meta_description': 'Search world defence news articles or browse latest updates.',
        }
    
    return render(request, 'news/search.html', context)


def source_detail(request, slug):
    """News source detail page."""
    source = get_object_or_404(NewsSource, slug=slug)
    
    articles = Article.objects.filter(
        source=source
    ).select_related('source', 'category').order_by('-published_at')
    
    paginator = Paginator(articles, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'source': source,
        'articles': page_obj,
        'page_title': f'{source.name} - World Defence News',
        'meta_description': f'Latest defence news from {source.name}.',
    }
    
    return render(request, 'news/source_detail.html', context)


def robots_txt(request):
    """Generate robots.txt"""
    return render(request, 'news/robots.txt', content_type='text/plain')

