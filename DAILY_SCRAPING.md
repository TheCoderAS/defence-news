# Daily News Scraping Setup

## Overview

The system is configured to automatically scrape news from all active sources daily and assign categories to articles.

## Features

- **Automatic Daily Scraping**: Scrapes all active news sources once per day
- **Automatic Categorization**: Articles are automatically assigned to categories based on keywords
- **Category Keywords**: Each category has associated keywords for smart categorization

## How It Works

### 1. Daily Scraping Task

The system runs a daily scraping task that:
- Scrapes all active news sources (RSS, API, HTML scrapers)
- Automatically assigns categories to new articles
- Categorizes any previously uncategorized articles

### 2. Automatic Category Assignment

Articles are automatically categorized based on keywords found in:
- Article title
- Article summary

**Category Keywords:**
- **Military**: military, defense, defence, armed forces, soldier, troop, combat, warfare
- **Navy**: navy, naval, ship, submarine, destroyer, frigate, carrier, maritime, sea, ocean
- **Air Force**: air force, aircraft, fighter, bomber, drone, uav, aviation, aerial
- **Army**: army, infantry, tank, artillery, ground forces, soldier, brigade, division
- **Cyber**: cyber, cybersecurity, hacking, malware, ransomware, digital, network security
- **Space**: space, satellite, missile defense, orbital, space force, rocket, launch
- **Geopolitics**: geopolitics, diplomacy, international relations, treaty, alliance, sanctions
- **Technology**: technology, innovation, ai, artificial intelligence, robotics, autonomous
- **Intelligence**: intelligence, spy, espionage, surveillance, reconnaissance
- **Defence Industry**: defense industry, contract, procurement, manufacturing

## Usage

### Manual Daily Scraping

Run the daily scraping command manually:

```bash
python manage.py scrape_daily
```

This will:
1. Scrape all active news sources
2. Automatically categorize new articles
3. Categorize any uncategorized existing articles

### Automatic Daily Scraping (with Celery)

If you have Celery and Redis set up:

1. **Start Celery Beat** (scheduler):
   ```bash
   celery -A defence_news beat --loglevel=info
   ```

2. The daily task will run automatically every 24 hours

3. **Schedule**: Configured in `defence_news/settings.py`:
   ```python
   CELERY_BEAT_SCHEDULE = {
       'daily-scrape-all-sources': {
           'task': 'news.tasks.daily_scrape_all',
           'schedule': 86400.0,  # 24 hours
       },
   }
   ```

### Windows Task Scheduler (Without Celery)

If you don't have Celery, use Windows Task Scheduler:

1. **Create a batch file** `daily_scrape.bat`:
   ```batch
   @echo off
   cd C:\Users\a387kuma\Documents\wordl_defence_news
   call venv\Scripts\activate.bat
   python manage.py scrape_daily
   ```

2. **Schedule it** in Windows Task Scheduler:
   - Open Task Scheduler
   - Create Basic Task
   - Set trigger: Daily at your preferred time
   - Set action: Start a program → Select `daily_scrape.bat`

### Categorize Existing Articles

To categorize articles that were created before categorization was added:

```bash
python manage.py shell
```

```python
from news.services.category_assigner import CategoryAssigner

assigner = CategoryAssigner()
result = assigner.categorize_all_uncategorized()
print(f"Categorized {result['categorized']} articles")
```

## Monitoring

### Check Scraping Logs

View scraping logs in Django admin:
- Go to `/admin/news/scrapelog/`
- See history of all scraping operations
- Check success/failure status
- View articles found/added/skipped

### Check Categories

View category assignments:
- Go to `/admin/news/article/`
- Filter by category to see categorized articles
- Articles without categories will show "---" in category field

## Customization

### Add More Category Keywords

Edit `news/services/category_assigner.py`:

```python
CATEGORY_KEYWORDS = {
    'Military': ['military', 'defense', ...],  # Add more keywords
    # ... other categories
}
```

### Change Scraping Schedule

Edit `defence_news/settings.py`:

```python
CELERY_BEAT_SCHEDULE = {
    'daily-scrape-all-sources': {
        'task': 'news.tasks.daily_scrape_all',
        'schedule': 86400.0,  # Change to desired seconds
    },
}
```

### Scrape Specific Sources Only

```bash
python manage.py shell
```

```python
from news.models import NewsSource
from news.services.news_ingestion import NewsIngestionService

service = NewsIngestionService()
source = NewsSource.objects.get(name="Defense News")
result = service.ingest_from_source(source)
```

## Troubleshooting

### Articles Not Being Categorized

1. Check if categories exist: `python manage.py shell` → `Category.objects.all()`
2. Run categorization manually: `python manage.py shell` → Use `CategoryAssigner`
3. Check keywords match: Articles need keywords from `CATEGORY_KEYWORDS` in title/summary

### Daily Scraping Not Running

1. **With Celery**: Check Celery beat is running
2. **Without Celery**: Check Windows Task Scheduler is configured
3. Check logs: `logs/django.log` or admin panel scrape logs

### Too Many/Few Articles

- Adjust source priorities in admin panel
- Disable sources you don't want
- Limit articles per scrape in `news/services/news_ingestion.py`

## Summary

- ✅ Daily scraping configured
- ✅ Automatic categorization enabled
- ✅ Works with or without Celery
- ✅ Easy to customize and monitor

