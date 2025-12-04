# Windows Setup Guide

## Important: Web Scraping Works Without WSL!

**You do NOT need WSL or Redis to use web scraping!** The scraping functionality (RSS feeds, API calls, HTML scraping) works perfectly on Windows natively. 

**WSL/Redis is ONLY needed if you want:**
- Automatic scheduled scraping (every 30 minutes/hour)
- Background task processing with Celery

**You can scrape manually without any of this:**
- Use the Django admin panel to trigger scraping manually
- Use Django shell to scrape programmatically
- All scraping services work natively on Windows

## Installing Redis (Optional - Only for Scheduled Scraping)

Redis is **optional** and only needed for automatic scheduled scraping. If you're fine with manual scraping, skip this entirely!

### Option 1: Using WSL (Windows Subsystem for Linux) - Only if you want scheduled scraping

1. **Install WSL** (if not already installed):
   ```powershell
   wsl --install
   ```
   Restart your computer after installation.

2. **Inside WSL**, install Redis:
   ```bash
   sudo apt update
   sudo apt install redis-server
   sudo service redis-server start
   ```

3. **Update Django settings** to use WSL Redis:
   ```env
   CELERY_BROKER_URL=redis://localhost:6379/0
   CELERY_RESULT_BACKEND=redis://localhost:6379/0
   ```

### Option 2: Using Memurai (Redis-compatible for Windows)

1. **Download Memurai** from: https://www.memurai.com/get-memurai

2. **Install Memurai** (it's Redis-compatible)

3. **Start Memurai** from Start Menu or:
   ```powershell
   net start Memurai
   ```

4. **Use the same Redis URLs** in your `.env` file

### Option 3: Using Docker Desktop

1. **Install Docker Desktop** for Windows: https://www.docker.com/products/docker-desktop

2. **Run Redis in Docker**:
   ```powershell
   docker run -d -p 6379:6379 --name redis redis:7-alpine
   ```

3. **Redis will be available** at `localhost:6379`

### Option 4: Manual Redis Installation (Advanced)

1. **Download Redis for Windows** from:
   - https://github.com/microsoftarchive/redis/releases
   - Or use: https://github.com/tporadowski/redis/releases

2. **Extract and run** `redis-server.exe`

## Running Without Redis (Recommended for Development)

**You can run the project completely without Redis/Celery!** This is actually the simplest setup:

1. **The Django server works perfectly** without Redis
2. **All web scraping works** - RSS, API, HTML scraping all function normally
3. **Manual scraping** can be triggered from the admin panel anytime
4. **No scheduled scraping** - but you can manually trigger it whenever you want

**This is the recommended approach for development and testing!**

### Manual Scraping via Admin

1. Start Django server:
   ```powershell
   python manage.py runserver
   ```

2. Go to Admin: http://localhost:8000/admin/

3. Navigate to **News Sources**

4. Select sources and use actions:
   - "Trigger RSS scraping"
   - "Trigger API scraping"  
   - "Trigger scraper"

### Manual Scraping via Django Shell

```powershell
python manage.py shell
```

```python
from news.models import NewsSource
from news.services.news_ingestion import NewsIngestionService

# Get a source
source = NewsSource.objects.first()

# Scrape manually
service = NewsIngestionService()
result = service.ingest_from_source(source)
print(f"Added {result['articles_added']} articles")
```

## Quick Start (Without Celery)

1. **Start Django**:
   ```powershell
   python manage.py runserver
   ```

2. **Access the site**: http://localhost:8000/

3. **Access admin**: http://localhost:8000/admin/

4. **Manually trigger scraping** from admin panel

## Installing Celery (Optional)

If you want scheduled scraping, install Celery:

```powershell
pip install celery redis
```

Then choose one of the Redis installation options above.

## Troubleshooting

### Redis Connection Error
- Make sure Redis is running
- Check if port 6379 is available
- Verify Redis URL in `.env` file

### Celery Not Working
- The project works fine without Celery
- Use manual scraping from admin instead
- Or install Redis using one of the options above

