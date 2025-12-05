"""
URL configuration for news app
"""
from django.urls import path
from . import views
from .feeds import LatestArticlesFeed, LatestArticlesAtomFeed, CategoryFeed

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('country/<str:country>/', views.country_news, name='country_news'),
    path('search/', views.search, name='search'),
    path('source/<slug:slug>/', views.source_detail, name='source_detail'),
    
    # RSS Feeds for SEO
    path('feed/', LatestArticlesFeed(), name='rss_feed'),
    path('feed/rss/', LatestArticlesFeed(), name='rss_feed_alt'),
    path('feed/atom/', LatestArticlesAtomFeed(), name='atom_feed'),
    path('feed/category/<slug:slug>/', CategoryFeed(), name='category_feed'),
]

