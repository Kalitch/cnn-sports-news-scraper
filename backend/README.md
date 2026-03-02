# Sports News Scraper - Backend

Robust Django backend for scraping CNN Sports headlines and exposing them via REST API.

## Overview

This backend provides a single API endpoint that:
- Scrapes CNN Sports website directly (no RSS feeds)
- Extracts today's articles with publication dates
- Returns data as JSON via REST API
- Handles errors gracefully with comprehensive logging

## Features

✅ **Direct HTML Scraping** - Uses BeautifulSoup to parse CNN Sports HTML
✅ **Today's Articles Only** - Filters to articles published today (UTC)
✅ **ISO 8601 Dates** - All dates normalized to UTC format
✅ **Error Handling** - Timeout handling, connection errors, parsing failures
✅ **Logging** - Comprehensive debug logging to file and console
✅ **Defensive** - Fallbacks for missing data, graceful degradation
✅ **Production Ready** - Proper configuration, security settings, error responses

## Technology Stack

- **Framework**: Django 4.2.9
- **API**: Django REST Framework 3.14.0
- **Scraping**: BeautifulSoup4 4.12.2
- **HTTP Requests**: requests 2.31.0
- **CORS**: django-cors-headers 4.3.1
- **Database**: SQLite 3

## Quick Start

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit: `http://localhost:8000/api/sports/today/`

## API Documentation

### GET /api/sports/today/

Returns today's sports articles from CNN.  Results are paginated using
standard DRF `PageNumberPagination`.  Each article object may include an
`image_url` property pointing to a thumbnail extracted from the original
news card.

Query parameters:

- `page` (int, default=1) – page number
- `page_size` (int, default=20) – number of articles per page

**Response (200 OK):**
```json
{
  "count": 158,
  "next": "http://localhost:8000/api/sports/today/?page=2&page_size=20",
  "previous": null,
  "results": [
    {
      "title": "Sports Headline Here",
      "link": "https://www.cnn.com/2026/03/02/sport/article",
      "publication_date": "2026-03-02T14:30:00Z"
    },
    {
      "title": "Another Sports Story",
      "link": "https://www.cnn.com/2026/03/02/sport/another",
      "publication_date": "2026-03-02T12:15:00Z"
    }
  ]
}
```

**Error Response (500):**
```json
{
  "error": "Failed to fetch articles",
  "detail": "Connection timeout after 10 seconds"
}
```

## Project Structure

```
backend/
├── django_project/          # Main Django project
│   ├── settings.py         # Configuration, logging, security
│   ├── urls.py             # URL routing to /api endpoints
│   └── wsgi.py             # WSGI application
├── sports/                  # Sports app
│   ├── models.py           # Article database model
│   ├── views.py            # /api/sports/today/ endpoint
│   ├── serializers.py      # DRF serializers with validation
│   ├── scraper.py          # CNN Sports scraper (⭐ Main logic)
│   ├── urls.py             # Sports app routes
│   ├── apps.py             # App configuration
│   └── admin.py            # Django admin interface
├── manage.py               # Django CLI
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables
└── README.md              # This file
```

## Scraper Details

The `CNNSportsScraper` class in `sports/scraper.py`:

```python
class CNNSportsScraper:
    # Fetch CNN Sports HTML with timeout
    fetch_page() -> Optional[str]
    
    # Parse HTML with BeautifulSoup
    parse_articles(html: str) -> List[Dict]
    
    # Extract article data from containers
    _extract_article_data(container) -> Optional[Dict]
    
    # Extract and normalize publication dates
    _extract_publication_date(container) -> Optional[str]
    
    # Convert date strings to ISO 8601 UTC format
    _normalize_date(time_text: str) -> Optional[str]
    
    # Main method: get today's articles only
    get_todays_articles() -> List[Dict]
```

## Configuration

Edit `django_project/settings.py` for:
- **REST_FRAMEWORK** - DRF options
- **CORS_ALLOWED_ORIGINS** - Frontend URLs
- **SCRAPER_TIMEOUT** - Request timeout
- **LOGGING** - Debug output configuration

## Logging

Logs are written to `logs/django.log` with timestamps and severity levels.

View logs:
```bash
tail -f logs/django.log
```

## Security

- Django security middleware enabled
- CSRF protection
- User-Agent headers for scraping
- Timeout protection (10s default)
- Input validation on all serializers
- Proper error messages (no exception details leaked)

## Testing

Unit and integration tests are included using Django's test framework. They exercise:

- The scraper module (`sports/scraper.py`) for basic fetch/parse behavior
- The `/api/sports/today/` view to ensure it returns JSON and a 200 response

Run all tests with:

```bash
cd backend
source venv/bin/activate          # if using virtualenv
python manage.py test               # runs tests under sports/tests/
```

Example output:
```
System check identified no issues (0 silenced).
Creating test database for alias 'default'...
...
----------------------------------------------------------------------
Ran 3 tests in 5.123s

OK
```

You may still call the endpoint directly for manual verification:

```bash
curl http://localhost:8000/api/sports/today/
```

Or using Python:

```bash
python -c "
import requests
r = requests.get('http://localhost:8000/api/sports/today/')
print(r.json())
"
```
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'django'` | Run `pip install -r requirements.txt` |
| `CORS errors in frontend` | Check `CORS_ALLOWED_ORIGINS` in settings |
| `No articles returned` | Check `logs/django.log` |
| `Timeout errors` | Increase `SCRAPER_TIMEOUT` |
| `Database errors` | Run `python manage.py migrate` |

## Performance

- First request: ~10 seconds (includes CNN scraping)
- Subsequent requests: ~10 seconds (no caching by default)
- For production: add caching or background tasks

## Production Deployment

For production:

1. Set `DEBUG = False` in settings
2. Generate new `SECRET_KEY`
3. Update `ALLOWED_HOSTS`
4. Use PostgreSQL instead of SQLite
5. Set `CSRF_TRUSTED_ORIGINS`
6. Use environment variables for secrets
7. Deploy with Gunicorn + Nginx
8. Enable HTTPS

## Dependencies

- Django 4.2.9 - Web framework
- djangorestframework 3.14.0 - REST API
- django-cors-headers 4.3.1 - CORS support
- requests 2.31.0 - HTTP requests
- beautifulsoup4 4.12.2 - HTML parsing

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check logs/django.log
2. Review BACKEND_SETUP.md
3. Check the scraper implementation in sports/scraper.py
