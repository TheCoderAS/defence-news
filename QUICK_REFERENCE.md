# Quick Reference Guide

## Common Commands

### Development

```bash
# Start development server
python manage.py runserver

# Start Celery worker
celery -A defence_news worker --loglevel=info

# Start Celery beat (scheduler)
celery -A defence_news beat --loglevel=info

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Initialize default data (categories and sources)
python manage.py init_data

# Collect static files
python manage.py collectstatic
```

### Database

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Django shell
python manage.py shell
```

### Admin Panel

Access at: `http://localhost:8000/admin/`

- **Articles**: View, edit, filter articles
- **News Sources**: Add/edit RSS feeds, API endpoints, scrapers
- **Categories**: Manage article categories
- **Scrape Logs**: View scraping history

### Manual Scraping

**Via Admin:**
1. Go to Admin → News Sources
2. Select sources
3. Choose action: "Trigger RSS scraping", "Trigger API scraping", or "Trigger scraper"
4. Click "Go"

**Via Django Shell:**
```python
from news.tasks import fetch_rss_feeds, fetch_api_feeds, fetch_scraper_feeds

# Scrape all RSS sources
fetch_rss_feeds.delay()

# Scrape specific source
from news.models import NewsSource
source = NewsSource.objects.get(name="Defense News")
fetch_rss_feeds.delay(source.id)
```

### API Endpoints

```bash
# List articles
GET /api/articles/

# Filter articles
GET /api/articles/?category=military&is_featured=true

# Search articles
GET /api/articles/?search=navy

# Article detail
GET /api/articles/{id}/

# Featured articles
GET /api/articles/featured/

# Latest articles
GET /api/articles/latest/?limit=20

# Articles by country
GET /api/articles/by_country/?country=USA

# Categories
GET /api/categories/

# Category articles
GET /api/categories/{slug}/articles/

# Sources
GET /api/sources/

# Source articles
GET /api/sources/{slug}/articles/
```

### Docker Commands

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f web
docker-compose logs -f celery

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Initialize data
docker-compose exec web python manage.py init_data

# Stop containers
docker-compose down
```

### Production (Ubuntu)

```bash
# Restart services
sudo systemctl restart defence-news
sudo systemctl restart celery celery-beat
sudo systemctl restart nginx

# View logs
sudo journalctl -u defence-news -f
tail -f logs/celery.log
sudo tail -f /var/log/nginx/error.log

# Check status
sudo systemctl status defence-news
sudo systemctl status celery
sudo systemctl status celery-beat
```

## File Locations

- **Settings**: `defence_news/settings.py`
- **Models**: `news/models.py`
- **Views**: `news/views.py`
- **API Views**: `news/api_views.py`
- **Tasks**: `news/tasks.py`
- **Services**: `news/services/`
- **Templates**: `templates/`
- **Static Files**: `static/` (create if needed)

## Environment Variables

Required in `.env`:
- `SECRET_KEY` - Django secret key
- `DEBUG` - True/False
- `ALLOWED_HOSTS` - Comma-separated hosts
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- `CELERY_BROKER_URL` - Redis URL
- `CELERY_RESULT_BACKEND` - Redis URL

## Troubleshooting

**Issue**: Celery tasks not running
- Check Redis is running: `redis-cli ping`
- Check Celery worker logs

**Issue**: No articles appearing
- Check news sources are active in admin
- Verify RSS URLs are correct
- Check scrape logs in admin

**Issue**: Static files 404
- Run: `python manage.py collectstatic`
- Check `STATIC_ROOT` in settings

**Issue**: Database errors
- Verify PostgreSQL is running
- Check database credentials in `.env`
- Run migrations: `python manage.py migrate`

## Useful Django Shell Commands

```python
from news.models import Article, NewsSource, Category

# Count articles
Article.objects.count()

# Latest articles
Article.objects.order_by('-published_at')[:10]

# Articles by category
Category.objects.get(name='Military').articles.all()

# Articles by source
NewsSource.objects.get(name='Defense News').articles.all()

# Featured articles
Article.objects.filter(is_featured=True)

# Search articles
Article.objects.filter(title__icontains='navy')
```

