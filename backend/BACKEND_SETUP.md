# Backend Setup Guide

Complete setup and configuration guide for the Django backend.

## Prerequisites

- Python 3.9 or higher
- pip or pipenv package manager
- Virtual environment (recommended)

## Installation Steps

### 1. Create Virtual Environment

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Migration

```bash
python manage.py migrate
```

### 4. Create Superuser (Optional for Admin)

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

## Environment Configuration

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Configure these variables in `.env`:

- `DEBUG` - Set to `False` in production
- `SECRET_KEY` - Generate a new secret key for production
- `CORS_ALLOWED_ORIGINS` - Comma-separated list of allowed frontend URLs
- `SCRAPER_TIMEOUT` - Request timeout for scraping (default: 10 seconds)

## API Endpoints

### GET /api/sports/today/

Fetches today's sports articles from CNN Sports.

**Request:**
```bash
curl http://localhost:8000/api/sports/today/
```

**Response:**
```json
[
  {
    "title": "Sports Headline",
    "link": "https://www.cnn.com/2026/03/02/sport/article-slug",
    "publication_date": "2026-03-02T14:30:00Z"
  }
]
```

**Error Response (500):**
```json
{
  "error": "Failed to fetch articles",
  "detail": "error message details"
}
```

## Project Structure

```
backend/
├── django_project/          # Main Django project
│   ├── settings.py         # Configuration settings
│   ├── urls.py             # URL routing
│   ├── wsgi.py             # WSGI application
│   └── __init__.py
├── sports/                  # Sports app
│   ├── models.py           # Database models
│   ├── views.py            # API views
│   ├── serializers.py      # DRF serializers
│   ├── scraper.py          # BeautifulSoup scraper
│   ├── urls.py             # App URLs
│   ├── apps.py             # App configuration
│   ├── admin.py            # Django admin config
│   └── __init__.py
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # README
```

## Scraper Details

The `CNNSportsScraper` class in `sports/scraper.py`:

- **fetch_page()** - Fetches CNN Sports HTML with timeout handling
- **parse_articles()** - Parses HTML using BeautifulSoup
- **_extract_article_data()** - Extracts title, link, and date
- **_normalize_date()** - Converts dates to ISO 8601 UTC format
- **get_todays_articles()** - Main method returning today's articles only

### Features

- ✅ HTML parsing with BeautifulSoup (no RSS feeds)
- ✅ Timeout handling (10 seconds default)
- ✅ User-Agent headers to avoid blocking
- ✅ UTC date normalization
- ✅ Comprehensive logging
- ✅ Error handling and fallbacks
- ✅ Defensive programming

## Troubleshooting

### ModuleNotFoundError

Ensure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Database Errors

Reset database:
```bash
rm db.sqlite3
python manage.py migrate
```

### CORS Issues

If frontend can't access backend, check `CORS_ALLOWED_ORIGINS` in settings.py

### Scraper Not Finding Articles

Check `logs/django.log` for detailed scraper debug output. CNN's HTML structure may have changed.

Enable more detailed logging by setting log level to DEBUG.

### Timeout Errors

Increase `SCRAPER_TIMEOUT` in settings.py or `.env` file.

## Logging

Logs are written to `logs/django.log` with both console and file output.

Log levels:
- `DEBUG` - Detailed information for debugging
- `INFO` - General information
- `ERROR` - Error messages

## Security Notes

### Development vs Production

- **Development**: DEBUG=True is fine locally
- **Production**: 
  - Set DEBUG=False
  - Generate new SECRET_KEY
  - Use environment variables for sensitive data
  - Set ALLOWED_HOSTS appropriately
  - Use HTTPS

### CORS Configuration

The current setup allows localhost only. For production:

```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
]
```

## Testing the API

The endpoint can be exercised manually or via automated tests.

### Manual Curl Request

```bash
curl http://localhost:8000/api/sports/today/
```

### Manual Python Request

```python
import requests

response = requests.get('http://localhost:8000/api/sports/today/')
articles = response.json()
print(articles)
```

### Postman

1. Create a new GET request
2. URL: `http://localhost:8000/api/sports/today/`
3. Send request
4. View response

### Automated Unit Tests

A small test suite lives under `sports/tests/` and covers the scraper module
and the API view. Run tests with the standard Django command:

```bash
python manage.py test
```

The tests will create a temporary test database and verify that
`get_todays_articles()` returns a list of dicts and that the view responds
with `200 OK` and JSON data.

### Docker Support

A Dockerfile is provided so the backend can be containerized. To build and
start the service alongside the frontend, use the root-level
`docker-compose.yml`:

```bash
docker-compose build backend

docker-compose up backend
```

The container will automatically apply migrations on startup and expose port
8000. Logs appear in the console; stop with Ctrl‑C.

You may also run the full multi-service stack with `docker-compose up` which
will start both backend and frontend containers together.

## Django Admin

Access Django admin at `http://localhost:8000/admin/` after creating a superuser.

## Performance Considerations

- First request may take 10+ seconds (CNN scraping)
- Consider caching article responses
- Add task queue (Celery) for background scraping
- Use CDN for static files in production

## Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn django_project.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

See Docker configuration in project root documentation.

## Further Reading

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
