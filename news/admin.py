"""
Django admin configuration for news app.
"""
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils import timezone
from django.db.models import Count
from django.http import JsonResponse
from django.urls import path
from django.shortcuts import render
from datetime import timedelta
from .models import Article, NewsSource, Category, ScrapeLog, SiteVisit

# Make Celery imports optional
try:
    from .tasks import fetch_rss_feeds, fetch_api_feeds, fetch_scraper_feeds
    CELERY_AVAILABLE = True
except ImportError:
    CELERY_AVAILABLE = False
    print("Celery tasks not available. Run `pip install celery` to enable scheduled scraping.")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'article_count', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    
    def article_count(self, obj):
        return obj.articles.count()
    article_count.short_description = 'Articles'


@admin.register(NewsSource)
class NewsSourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'source_type', 'country', 'is_active', 'priority', 'article_count', 'last_scraped']
    list_filter = ['source_type', 'is_active', 'country']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    actions = ['trigger_rss_scraping', 'trigger_api_scraping', 'trigger_scraper']
    
    def article_count(self, obj):
        return obj.articles.count()
    article_count.short_description = 'Articles'
    
    def last_scraped(self, obj):
        last_log = obj.scrape_logs.order_by('-started_at').first()
        if last_log:
            return last_log.started_at.strftime('%Y-%m-%d %H:%M')
        return 'Never'
    last_scraped.short_description = 'Last Scraped'
    
    def trigger_rss_scraping(self, request, queryset):
        if CELERY_AVAILABLE:
            for source in queryset.filter(source_type='rss', is_active=True):
                fetch_rss_feeds.delay(source.id)
            self.message_user(request, f"Triggered RSS scraping for {queryset.count()} sources.")
        else:
            self.message_user(request, "Celery is not available. Please install celery and redis.", level='error')
    trigger_rss_scraping.short_description = "Trigger RSS scraping"
    
    def trigger_api_scraping(self, request, queryset):
        if CELERY_AVAILABLE:
            for source in queryset.filter(source_type='api', is_active=True):
                fetch_api_feeds.delay(source.id)
            self.message_user(request, f"Triggered API scraping for {queryset.count()} sources.")
        else:
            self.message_user(request, "Celery is not available. Please install celery and redis.", level='error')
    trigger_api_scraping.short_description = "Trigger API scraping"
    
    def trigger_scraper(self, request, queryset):
        if CELERY_AVAILABLE:
            for source in queryset.filter(source_type='scraper', is_active=True):
                fetch_scraper_feeds.delay(source.id)
            self.message_user(request, f"Triggered scraper for {queryset.count()} sources.")
        else:
            self.message_user(request, "Celery is not available. Please install celery and redis.", level='error')
    trigger_scraper.short_description = "Trigger scraper"


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'source', 'category', 'published_at', 'view_count', 'is_featured']
    list_filter = ['category', 'source', 'is_featured', 'published_at']
    search_fields = ['title', 'summary', 'full_text']
    readonly_fields = ['slug', 'created_at', 'updated_at', 'view_count']
    date_hierarchy = 'published_at'
    prepopulated_fields = {'slug': ('title',)}
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('delete-by-date/', self.admin_site.admin_view(self.delete_by_date_view), name='news_article_delete_by_date'),
            path('delete-by-category/', self.admin_site.admin_view(self.delete_by_category_view), name='news_article_delete_by_category'),
        ]
        return custom_urls + urls
    
    def delete_by_category_view(self, request):
        """Custom view to delete articles by category."""
        from django.contrib import messages
        from .models import Article, Category
        
        context = {
            'title': 'Delete Articles by Category',
            'opts': self.model._meta,
            'has_view_permission': self.has_view_permission(request),
        }
        
        # Get all categories with article counts
        categories = Category.objects.annotate(
            article_count=Count('articles')
        ).order_by('name')
        context['categories'] = categories
        
        if request.method == 'POST':
            category_id = request.POST.get('category_id')
            confirm = request.POST.get('confirm')
            
            if category_id:
                try:
                    category = Category.objects.get(id=category_id)
                    articles_to_delete = Article.objects.filter(category=category)
                    count = articles_to_delete.count()
                    
                    if confirm == 'yes':
                        # Actually delete the articles
                        articles_to_delete.delete()
                        messages.success(request, f'Successfully deleted {count} articles from category "{category.name}".')
                        context['deleted'] = True
                        context['deleted_count'] = count
                        context['deleted_category'] = category.name
                        # Refresh categories after deletion
                        categories = Category.objects.annotate(
                            article_count=Count('articles')
                        ).order_by('name')
                        context['categories'] = categories
                    else:
                        # Show preview
                        context['preview'] = True
                        context['articles_count'] = count
                        context['selected_category'] = category
                        # Get breakdown by source
                        breakdown = articles_to_delete.values('source__name').annotate(
                            count=Count('id')
                        ).order_by('-count')[:20]
                        context['breakdown'] = breakdown
                        # Get sample articles
                        context['sample_articles'] = articles_to_delete[:10]
                        
                except Category.DoesNotExist:
                    messages.error(request, 'Category not found.')
            else:
                messages.error(request, 'Please select a category.')
        
        context['total_articles'] = Article.objects.count()
        
        return render(request, 'admin/news/delete_by_category.html', context)
    
    def delete_by_date_view(self, request):
        """Custom view to delete articles by date range."""
        from django.contrib import messages
        from datetime import datetime
        from .models import Article
        
        context = {
            'title': 'Delete Articles by Date',
            'opts': self.model._meta,
            'has_view_permission': self.has_view_permission(request),
        }
        
        if request.method == 'POST':
            date_from = request.POST.get('date_from')
            date_to = request.POST.get('date_to')
            confirm = request.POST.get('confirm')
            
            if date_from and date_to:
                try:
                    from_date = datetime.strptime(date_from, '%Y-%m-%d').date()
                    to_date = datetime.strptime(date_to, '%Y-%m-%d').date()
                    
                    # Get articles in date range
                    articles_to_delete = Article.objects.filter(
                        published_at__date__gte=from_date,
                        published_at__date__lte=to_date
                    )
                    count = articles_to_delete.count()
                    
                    if confirm == 'yes':
                        # Actually delete the articles
                        articles_to_delete.delete()
                        messages.success(request, f'Successfully deleted {count} articles from {date_from} to {date_to}.')
                        context['deleted'] = True
                        context['deleted_count'] = count
                    else:
                        # Show preview
                        context['preview'] = True
                        context['articles_count'] = count
                        context['date_from'] = date_from
                        context['date_to'] = date_to
                        # Get breakdown by source
                        from django.db.models import Count
                        breakdown = articles_to_delete.values('source__name').annotate(
                            count=Count('id')
                        ).order_by('-count')[:20]
                        context['breakdown'] = breakdown
                        # Get sample articles
                        context['sample_articles'] = articles_to_delete[:10]
                        
                except ValueError as e:
                    messages.error(request, f'Invalid date format: {e}')
            else:
                messages.error(request, 'Please select both start and end dates.')
        
        # Get date statistics for reference
        from django.db.models.functions import TruncDate
        from django.db.models import Count
        
        date_stats = Article.objects.annotate(
            date=TruncDate('published_at')
        ).values('date').annotate(
            count=Count('id')
        ).order_by('-date')[:30]  # Last 30 unique dates
        
        context['date_stats'] = date_stats
        context['total_articles'] = Article.objects.count()
        
        return render(request, 'admin/news/delete_by_date.html', context)
    
    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['delete_by_date_url'] = reverse('admin:news_article_delete_by_date')
        extra_context['delete_by_category_url'] = reverse('admin:news_article_delete_by_category')
        return super().changelist_view(request, extra_context)


@admin.register(ScrapeLog)
class ScrapeLogAdmin(admin.ModelAdmin):
    list_display = ['source', 'status', 'articles_found', 'articles_added', 'articles_skipped', 'started_at', 'duration']
    list_filter = ['status', 'started_at', 'source']
    search_fields = ['source__name', 'error_message']
    readonly_fields = ['started_at', 'completed_at', 'duration_seconds']
    date_hierarchy = 'started_at'
    
    def duration(self, obj):
        if obj.duration_seconds:
            return f"{obj.duration_seconds:.2f}s"
        return '-'
    duration.short_description = 'Duration'


class AnalyticsAdmin:
    """
    Custom admin view for site analytics.
    """
    def analytics_view(self, request):
        """Main analytics dashboard view."""
        # Get filter parameters
        region_filter = request.GET.get('region', '')
        country_filter = request.GET.get('country', '')
        date_from = request.GET.get('date_from', '')
        date_to = request.GET.get('date_to', '')
        
        # Default to last 30 days
        if not date_from:
            date_from = (timezone.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        if not date_to:
            date_to = timezone.now().strftime('%Y-%m-%d')
        
        # Build query
        visits = SiteVisit.objects.filter(
            visited_at__date__gte=date_from,
            visited_at__date__lte=date_to,
            is_bot=False
        )
        
        if region_filter:
            visits = visits.filter(region=region_filter)
        if country_filter:
            visits = visits.filter(country=country_filter)
        
        # Get daily visit counts
        daily_visits = visits.extra(
            select={'day': "DATE(visited_at)"}
        ).values('day').annotate(
            count=Count('id')
        ).order_by('day')
        
        # Get region statistics
        region_stats = visits.values('region').annotate(
            count=Count('id')
        ).order_by('-count')[:20]
        
        # Get country statistics
        country_stats = visits.values('country').annotate(
            count=Count('id')
        ).order_by('-count')[:20]
        
        # Get total visits
        total_visits = visits.count()
        unique_visitors = visits.values('ip_address').distinct().count()
        
        # Get unique regions and countries for filters
        regions = SiteVisit.objects.exclude(region='').values_list('region', flat=True).distinct().order_by('region')
        countries = SiteVisit.objects.exclude(country='').values_list('country', flat=True).distinct().order_by('country')
        
        context = {
            'title': 'Site Analytics',
            'daily_visits': list(daily_visits),
            'region_stats': list(region_stats),
            'country_stats': list(country_stats),
            'total_visits': total_visits,
            'unique_visitors': unique_visitors,
            'regions': regions,
            'countries': countries,
            'current_region': region_filter,
            'current_country': country_filter,
            'date_from': date_from,
            'date_to': date_to,
        }
        
        return render(request, 'admin/news/analytics.html', context)
    
    def analytics_api(self, request):
        """API endpoint for analytics data (for charts)."""
        region_filter = request.GET.get('region', '')
        country_filter = request.GET.get('country', '')
        date_from = request.GET.get('date_from', '')
        date_to = request.GET.get('date_to', '')
        
        if not date_from:
            date_from = (timezone.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        if not date_to:
            date_to = timezone.now().strftime('%Y-%m-%d')
        
        visits = SiteVisit.objects.filter(
            visited_at__date__gte=date_from,
            visited_at__date__lte=date_to,
            is_bot=False
        )
        
        if region_filter:
            visits = visits.filter(region=region_filter)
        if country_filter:
            visits = visits.filter(country=country_filter)
        
        # Daily visits for chart
        daily_visits = visits.extra(
            select={'day': "DATE(visited_at)"}
        ).values('day').annotate(
            count=Count('id')
        ).order_by('day')
        
        return JsonResponse({
            'daily_visits': list(daily_visits),
            'total': visits.count(),
            'unique': visits.values('ip_address').distinct().count()
        })


@admin.register(SiteVisit)
class SiteVisitAdmin(admin.ModelAdmin):
    list_display = ['ip_address', 'country', 'region', 'city', 'path', 'visited_at', 'is_bot']
    list_filter = ['country', 'region', 'is_bot', 'visited_at']
    search_fields = ['ip_address', 'path', 'user_agent']
    readonly_fields = ['ip_address', 'user_agent', 'referer', 'path', 'country', 'region', 'city', 'visited_at', 'is_bot', 'session_id']
    date_hierarchy = 'visited_at'
    
    def has_add_permission(self, request):
        return False  # Prevent manual creation
    
    def has_change_permission(self, request, obj=None):
        return False  # Prevent editing
    
    def get_urls(self):
        urls = super().get_urls()
        analytics = AnalyticsAdmin()
        custom_urls = [
            path('analytics/', self.admin_site.admin_view(analytics.analytics_view), name='news_sitevisit_analytics'),
            path('analytics/api/', self.admin_site.admin_view(analytics.analytics_api), name='news_sitevisit_analytics_api'),
        ]
        return custom_urls + urls
    
    def changelist_view(self, request, extra_context=None):
        # Add link to analytics in the changelist
        extra_context = extra_context or {}
        try:
            extra_context['analytics_url'] = reverse('admin:news_sitevisit_analytics')
        except:
            pass
        return super().changelist_view(request, extra_context)
