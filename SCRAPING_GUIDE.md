# Web Scraping Guide - Windows (No WSL Required!)

## ✅ Web Scraping Works Natively on Windows!

**You do NOT need WSL, Redis, or Celery to do web scraping!** All scraping functionality works perfectly on Windows.

## What Works Without Redis/Celery

✅ **RSS Feed Parsing** - Works perfectly  
✅ **API Calls** - Works perfectly  
✅ **HTML Scraping** - Works perfectly  
✅ **Manual Scraping** - Works perfectly  
✅ **Django Admin** - Works perfectly  
✅ **All Frontend Pages** - Work perfectly  

## What Requires Redis/Celery

❌ **Automatic Scheduled Scraping** - Only this requires Redis/Celery  
❌ **Background Task Processing** - Only this requires Redis/Celery  

**But you can trigger scraping manually anytime, so scheduled scraping is optional!**

## How to Scrape Without Redis/Celery

### Method 1: Django Admin Panel (Easiest)

1. **Start Django server:**
   ```powershell
   python manage.py runserver
   ```

2. **Go to Admin:** http://localhost:8000/admin/

3. **Navigate to:** News Sources

4. **Select sources** you want to scrape

5. **Choose action:**
   - "Trigger RSS scraping" (for RSS sources)
   - "Trigger API scraping" (for API sources)
   - "Trigger scraper" (for HTML scraper sources)

6. **Click "Go"** - Scraping happens immediately!

### Method 2: Django Shell (Programmatic)

```powershell
python manage.py shell
```

```python
from news.models import NewsSource
from news.services.news_ingestion import NewsIngestionService

# Get a source
source = NewsSource.objects.get(name="Defense News")

# Scrape it
service = NewsIngestionService()
result = service.ingest_from_source(source)

print(f"Found: {result['articles_found']} articles")
print(f"Added: {result['articles_added']} articles")
print(f"Skipped: {result['articles_skipped']} duplicates")
```

### Method 3: Management Command (Custom)

You can create a custom management command:

```python
# news/management/commands/scrape_all.py
from django.core.management.base import BaseCommand
from news.models import NewsSource
from news.services.news_ingestion import NewsIngestionService

class Command(BaseCommand):
    help = 'Scrape all active news sources'

    def handle(self, *args, **options):
        service = NewsIngestionService()
        sources = NewsSource.objects.filter(is_active=True)
        
        for source in sources:
            self.stdout.write(f"Scraping {source.name}...")
            result = service.ingest_from_source(source)
            self.stdout.write(
                self.style.SUCCESS(
                    f"  Added {result['articles_added']} articles"
                )
            )
```

Then run:
```powershell
python manage.py scrape_all
```

## Testing Scraping

### Test RSS Feed Parsing

```python
from news.services.rss_parser import RSSParser

parser = RSSParser()
result = parser.parse_feed("https://www.defensenews.com/arc/outboundfeeds/rss/")

print(f"Found {len(result['entries'])} articles")
for entry in result['entries'][:5]:
    print(f"- {entry['title']}")
```

### Test HTML Scraping

```python
from news.services.html_scraper import HTMLScraper

scraper = HTMLScraper()
result = scraper.scrape_article("https://example.com/article")

print(f"Title: {result['title']}")
print(f"Summary: {result['summary'][:100]}...")
```

### Test API Client

```python
from news.services.api_client import APIClient

client = APIClient()
result = client.fetch_news("https://api.example.com/news")

print(f"Found {len(result['articles'])} articles")
```

## Scraping All Sources at Once

```python
from news.models import NewsSource
from news.services.news_ingestion import NewsIngestionService

service = NewsIngestionService()

# Scrape all RSS sources
rss_sources = NewsSource.objects.filter(source_type='rss', is_active=True)
for source in rss_sources:
    print(f"Scraping {source.name}...")
    result = service.ingest_from_source(source)
    print(f"  Added {result['articles_added']} articles\n")
```

## Scheduling Without Celery (Windows Task Scheduler)

If you want automatic scraping without Redis/Celery, use Windows Task Scheduler:

1. **Create a batch file** `scrape.bat`:
   ```batch
   @echo off
   cd C:\Users\a387kuma\Documents\wordl_defence_news
   call venv\Scripts\activate.bat
   python manage.py shell -c "from news.models import NewsSource; from news.services.news_ingestion import NewsIngestionService; service = NewsIngestionService(); [service.ingest_from_source(s) for s in NewsSource.objects.filter(is_active=True)]"
   ```

2. **Or create a Python script** `scrape_all.py`:
   ```python
   import os
   import django
   
   os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'defence_news.settings')
   django.setup()
   
   from news.models import NewsSource
   from news.services.news_ingestion import NewsIngestionService
   
   service = NewsIngestionService()
   for source in NewsSource.objects.filter(is_active=True):
       service.ingest_from_source(source)
   ```

3. **Schedule it** in Windows Task Scheduler to run every 30 minutes/hour

## Summary

- ✅ **Web scraping works natively on Windows** - No WSL needed!
- ✅ **All scraping services work** - RSS, API, HTML scraping
- ✅ **Manual scraping is easy** - Use admin panel or Django shell
- ❌ **Scheduled scraping requires Redis** - But it's optional!
- 💡 **Recommendation**: Start with manual scraping, add Redis later if needed

