"""
URL configuration for defence_news project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap, index as sitemap_index
from news.sitemaps import ArticleSitemap, CategorySitemap, StaticViewSitemap, NewsSitemap
from news.views import robots_txt

# Main sitemaps
sitemaps = {
    'articles': ArticleSitemap,
    'categories': CategorySitemap,
    'static': StaticViewSitemap,
}

# Google News sitemap (separate for better indexing)
news_sitemaps = {
    'news': NewsSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('robots.txt', robots_txt, name='robots_txt'),
    # Main sitemap
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    # Google News sitemap (for recent articles)
    path('sitemap-news.xml', sitemap, {'sitemaps': news_sitemaps}, name='news_sitemap'),
    path('api/', include('news.api_urls')),
    path('', include('news.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
