# Sports News Scraper - Complete Project Documentation

A full-stack web application that scrapes CNN Sports headlines and displays them in a modern React interface.

**Live Demo Required:** Start the servers as described in QUICKSTART.md

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Architecture](#architecture)
- [API Documentation](#api-documentation)
- [Setup Instructions](#setup-instructions)
- [Development](#development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)
- [Learning Outcomes](#learning-outcomes)

---

## Project Overview

### What Is It?

A production-ready full-stack web application that:

1. **Scrapes** CNN Sports website for today's articles
2. **Serves** article data via REST API (Django backend)
3. **Displays** articles in a beautiful React UI (frontend)
4. **Works** seamlessly on mobile, tablet, and desktop

### Why This Stack?

- **Django + DRF** - Robust, scalable backend with built-in admin
- **BeautifulSoup** - Direct HTML scraping (no RSS feed dependency)
- **React 18** - Modern UI with functional components and hooks
- **Plain CSS** - No framework bloat, full control over styling
- **SQLite** - Quick development without external DB setup

### Who Is This For?

- **Learning** - Understand full-stack development
- **Portfolios** - Impressive project to showcase skills
- **Production** - Ready to deploy with minimal changes
- **Reference** - Copy patterns for your own projects
<img width="3024" height="4386" alt="Screenshot 2026-03-02 at 16-26-03 Sports News Scraper" src="https://github.com/user-attachments/assets/ae09d53f-e32c-41d6-9239-3509e834eb65" />

---

## Features

### Backend Features

✅ **CNN Sports Scraper** - BeautifulSoup-based HTML parser

✅ **Smart Date Handling** - Normalizes multiple date formats to ISO 8601 UTC

✅ **Error Resilience** - Timeouts, fallbacks, graceful degradation

✅ **REST API** - Clean JSON response format

✅ **CORS Enabled** - Works with frontend on different port

✅ **Comprehensive Logging** - Debug and troubleshoot easily

✅ **Django Admin** - Manage articles through web interface

✅ **Production Ready** - Security headers, CSRF protection, etc.

### Frontend Features

✅ **React Hooks** - Modern functional components

✅ **Responsive Design** - Mobile-first approach

✅ **Loading State** - Animated spinner

✅ **Error Handling** - User-friendly error messages with retry

✅ **Empty State** - Graceful fallback messaging

✅ **Date Formatting** - Human-readable article timestamps

✅ **Smooth Animations** - Subtle CSS transitions and keyframes

✅ **Accessibility** - WCAG compliant, keyboard navigable

✅ **Zero Dependencies** - No npm packages except React and React DOM

### API Features

✅ **Single Endpoint** - GET /api/sports/today/

✅ **JSON Response** - Standard REST format

✅ **Status Codes** - Proper HTTP status handling

✅ **Error Details** - Helpful error messages

✅ **CORS Support** - Configurable origins

---

## Technology Stack

### Backend

| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.9+ | Language |
| Django | 4.2.9 | Web framework |
| Django REST Framework | 3.14.0 | API framework |
| BeautifulSoup4 | 4.12.2 | HTML parsing |
| requests | 2.31.0 | HTTP requests |
| django-cors-headers | 4.3.1 | CORS support |
| SQLite | 3 | Database |

### Frontend

| Technology | Version | Purpose |
|-----------|---------|---------|
| Node.js | 14+ | Runtime |
| React | 18 | UI library |
| React DOM | 18 | DOM renderer |
| Fetch API | Built-in | HTTP requests |
| CSS3 | Built-in | Styling |
| Intl API | Built-in | Date localization |

---

## Quick Start

### 1. Backend (Terminal 1)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Backend running at: http://localhost:8000

### 2. Frontend (Terminal 2)

```bash
cd frontend
npx create-react-app . --template minimal
npm install
npm start
```

Frontend running at: http://localhost:3000

### 3. View Application

Open browser to: **http://localhost:3000**

You should see sports articles displayed!

---

## Project Structure

```
sports-news-scraper/
│
├── backend/                          # Django REST API
│   ├── django_project/              # Main project folder
│   │   ├── __init__.py
│   │   ├── settings.py              # All configuration
│   │   ├── urls.py                  # URL routing
│   │   └── wsgi.py                  # WSGI config
│   │
│   ├── sports/                      # Sports app (business logic)
│   │   ├── __init__.py
│   │   ├── models.py                # Article database model
│   │   ├── views.py                 # API views
│   │   ├── serializers.py           # DRF serializers
│   │   ├── urls.py                  # App URL routing
│   │   ├── apps.py                  # App configuration
│   │   ├── admin.py                 # Django admin integration
│   │   └── scraper.py               # ⭐ BeautifulSoup scraper
│   │
│   ├── manage.py                    # Django CLI
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment template
│   ├── README.md                    # Backend documentation
│   └── BACKEND_SETUP.md            # Detailed setup guide
│
├── frontend/                         # React application
│   ├── src/
│   │   ├── App.jsx                  # ⭐ Main component (all logic)
│   │   ├── App.css                  # ⭐ Complete styling
│   │   ├── index.jsx                # Entry point
│   │   └── index.css                # Global styles
│   │
│   ├── package.json                 # npm dependencies
│   ├── public/                      # Static assets
│   │   └── index.html               # HTML template
│   ├── README.md                    # Frontend documentation
│   └── FRONTEND_SETUP.md           # Detailed setup guide
│
└── Documentation/                    # Root-level docs
    ├── START_HERE.txt               # Welcome guide
    ├── QUICKSTART.md                # 5-minute setup
    ├── README.md                    # This file
    ├── PROJECT_SUMMARY.md           # Executive summary
    ├── PROJECT_STRUCTURE.txt        # Detailed structure
    ├── FILE_VERIFICATION.txt        # File checklist
    ├── testing.md                   # Testing guide
    └── SETUP.sh                     # Automated setup
```

### Key Files Explained

| File | Purpose | Review Time |
|------|---------|------------|
| backend/sports/scraper.py | Core scraping logic | 15 min |
| backend/django_project/settings.py | All Django config | 10 min |
| frontend/App.jsx | React component & logic | 10 min |
| frontend/App.css | Complete CSS styling | 15 min |
| backend/README.md | Backend overview | 5 min |
| frontend/README.md | Frontend overview | 5 min |

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│ Browser (http://localhost:3000)                         │
│ ┌──────────────────────────────────────────────────┐   │
│ │ React App (App.jsx)                              │   │
│ │ - State: articles[], loading, error              │   │
│ │ - useEffect: fetch on mount                      │   │
│ │ - Events: refresh, retry                         │   │
│ │ - Render: grid of article cards                  │   │
│ └──────────────────────────────────────────────────┘   │
│                      ↓ HTTP GET                         │
│           (JSON response expected)                      │
│                                                         │
└─────────────────────────────────────────────────────────┘
                      ↓
            CORS: localhost:3000
                 or 127.0.0.1:3000
                      ↓
┌─────────────────────────────────────────────────────────┐
│ Server (http://localhost:8000)                          │
│ ┌──────────────────────────────────────────────────┐   │
│ │ Django REST API                                  │   │
│ │ ┌──────────────────────────────────────────────┐ │   │
│ │ │ GET /api/sports/today/ (views.today_articles)│ │   │
│ │ └──────────────────────────────────────────────┘ │   │
│ │ ↓                                                │   │
│ │ ┌──────────────────────────────────────────────┐ │   │
│ │ │ CNN Sports Scraper (scraper.py)              │ │   │
│ │ │ - fetch_page(): HTTP GET to CNN.com          │ │   │
│ │ │ - parse_articles(): BeautifulSoup parse      │ │   │
│ │ │ - _normalize_date(): ISO 8601 format         │ │   │
│ │ │ - get_todays_articles(): Filter to today     │ │   │
│ │ └──────────────────────────────────────────────┘ │   │
│ │         ↓ (BeautifulSoup parses)                │   │
│ │    https://www.cnn.com/sport (HTML)             │   │
│ │                                                  │   │
│ │ Serializer converts to JSON                      │   │
│ └──────────────────────────────────────────────────┘   │
│                                                         │
│ Database: db.sqlite3                                    │
│ - Article table (title, link, publication_date)        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Data Flow

```
1. User loads http://localhost:3000
            ↓
2. React App mounts, useEffect triggers
            ↓
3. fetch('http://localhost:8000/api/sports/today/')
            ↓
4. Django route matches: /api/sports/today/
            ↓
5. views.today_articles() called
            ↓
6. CNNSportsScraper.get_todays_articles()
            ↓
7. Scraper:
   - Fetches HTML from CNN.com via HTTP
   - Parses with BeautifulSoup
   - Extracts title, link, date
   - Normalizes dates to ISO 8601 UTC
   - Filters to today only
            ↓
8. SportsArticleSerializer converts to JSON
            ↓
9. JSON response sent to frontend
            ↓
10. React state updated: setArticles(data)
            ↓
11. Components re-render with new articles
            ↓
12. User sees article cards in browser
```

---

## API Documentation

### Endpoint: GET /api/sports/today/

Fetch today's sports articles from CNN Sports.

#### Request

```http
GET http://localhost:8000/api/sports/today/
Content-Type: application/json
```

#### Success Response (200 OK)

```json
[
  {
    "title": "Lakers edge Warriors in thriller",
    "link": "https://www.cnn.com/2026/03/02/sport/nba-game",
    "publication_date": "2026-03-02T14:30:00Z"
  },
  {
    "title": "Tennis: Djokovic advances to semifinals",
    "link": "https://www.cnn.com/2026/03/02/sport/tennis-update",
    "publication_date": "2026-03-02T12:15:00Z"
  }
]
```

#### Error Response (500)

```json
{
  "error": "Failed to fetch articles",
  "detail": "Connection timeout after 10 seconds"
}
```

#### Response Headers

```
Content-Type: application/json
Access-Control-Allow-Origin: http://localhost:3000
```

#### Testing

**Using curl:**
```bash
curl http://localhost:8000/api/sports/today/
```

**Using Python:**
```python
import requests
response = requests.get('http://localhost:8000/api/sports/today/')
articles = response.json()
for article in articles:
    print(f"{article['title']}")
```

**Using JavaScript/Fetch:**
```javascript
fetch('http://localhost:8000/api/sports/today/')
  .then(r => r.json())
  .then(articles => console.log(articles));
```

---

## Setup Instructions

### Detailed Backend Setup

See **backend/BACKEND_SETUP.md** for:
- Virtual environment setup
- Dependency installation
- Database migration
- Django admin user creation
- Environment configuration
- Troubleshooting guide
- CORS configuration
- Production deployment

### Detailed Frontend Setup

See **frontend/FRONTEND_SETUP.md** for:
- Create React App setup
- Component structure
- CSS customization
- Building for production
- Deployment options
- Testing guide
- Performance optimization

---

## Development

### Code Organization

**Backend (Django)**
- Views handle HTTP requests
- Serializers validate and format data
- Scraper module isolated for testing
- Models store data persistence
- Settings centralize configuration

**Frontend (React)**
- Single App.jsx component handles all logic
- useEffect fetches data on mount
- useState manages UI state
- formatDate converts ISO dates
- fetchArticles handles API calls

### Making Changes

**Backend:**
```bash
cd backend
# Modify files
python manage.py migrate  # If changed models
python manage.py runserver  # Auto-reloads
```

**Frontend:**
```bash
cd frontend
# Modify files
# Auto-saves and reloads in browser
```

### Code Style

**Python:**
- Follow PEP 8
- Use type hints
- Document functions
- Comprehensive logging

**JavaScript/CSS:**
- Meaningful variable names
- Comments for complex logic
- CSS variables for consistency
- Semantic HTML

---

## Testing

### Manual Testing

See **testing.md** for detailed testing procedures:
- API endpoint testing (curl, Python, Postman)
- Frontend functionality testing
- Responsive design testing
- Error state testing
- Performance testing
- Browser compatibility testing

### Automated Testing

Both backend and frontend include automated unit tests.

**Backend:**
```bash
cd backend
source venv/bin/activate          # if using virtualenv
python manage.py test              # runs tests under sports/tests/
```

**Frontend:**
```bash
cd frontend
npm install                      # ensure dev deps are installed
npm test                         # launches CRA jest runner
```

Tests cover scraper functionality, API responses, and React rendering states.

### Docker Support

A `Dockerfile` exists in both `backend/` and `frontend/`, and there's a `docker-compose.yml` at
project root for easy spinning up both services together.

To build and run containers:

```bash
# build
docker-compose build
# start services (backend on 8000, frontend on 3000)
docker-compose up
```

The backend container will apply migrations automatically and serve via Gunicorn.
The frontend container either runs the development server (for convenience) or
serves a production build depending on the command defined in the compose file.

You can still access the app at `http://localhost:3000` and the API at
`http://localhost:8000/api/sports/today/` when containers are running.

### Test Cases

See **testing.md** for:
- "Load the application" test
- "Articles display" test
- "Error handling" test
- "Mobile responsive" test
- "API response time" test
- "Offline behavior" test

---

## Deployment

### Quick Deployment Steps

#### Backend (Heroku)

```bash
# Install Heroku CLI
# heroku login
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
```

#### Frontend (Netlify)

```bash
# Build
cd frontend && npm run build

# Deploy via Netlify UI or:
npm install -g netlify-cli
netlify deploy --prod --dir=build
```

#### Both (Traditional Server)

```bash
# Server: Ubuntu/Debian
sudo apt update
sudo apt install python3.9 python3.9-venv nodejs npm nginx

# Setup backend
cd /var/www/sports-scraper/backend
python3.9 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
gunicorn django_project.wsgi:application

# Setup frontend
cd /var/www/sports-scraper/frontend
npm install
npm run build
# Configure nginx to serve build/ folder
```

See **backend/BACKEND_SETUP.md** for production configuration.

---

## Troubleshooting

### Backend Issues

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'django'` | Run: `pip install -r requirements.txt` |
| Port 8000 in use | Run: `python manage.py runserver 8001` |
| Database errors | Run: `python manage.py migrate` |
| No articles returned | Check logs/django.log, verify CNN URL |
| CORS errors in frontend | Verify backend CORS_ALLOWED_ORIGINS setting |

### Frontend Issues

| Problem | Solution |
|---------|----------|
| `npm command not found` | Install Node.js from nodejs.org |
| Port 3000 in use | Run: `PORT=3001 npm start` |
| Module not found | Run: `npm install` |
| CORS error | Ensure backend is running on port 8000 |
| Articles not showing | Check browser console (F12) for errors |

### Complete Troubleshooting

See:
- START_HERE.txt - Quick troubleshooting
- QUICKSTART.md - Setup troubleshooting
- testing.md - Testing troubleshooting
- backend/BACKEND_SETUP.md - Backend troubleshooting
- frontend/FRONTEND_SETUP.md - Frontend troubleshooting

---

## Learning Outcomes

### What You'll Learn

#### Django & Python
- REST API design with Django REST Framework
- Web scraping with BeautifulSoup
- Database models and migrations
- Django settings and configuration
- Error handling and logging
- CORS and security headers

#### React & JavaScript
- Functional components and hooks
- useState and useEffect patterns
- Fetch API and async/await
- Error handling in React
- Component lifecycle
- Conditional rendering

#### Frontend Development
- CSS Grid and Flexbox layouts
- Responsive design techniques
- CSS variables and theming
- Animation and transitions
- Accessibility (WCAG)
- Mobile-first design

#### Full-Stack Development
- Client-server architecture
- HTTP protocols and REST API
- JSON data format
- CORS and cross-origin requests
- Development workflows
- Version control with Git

### Skills Demonstrated

✅ Backend development (Django)
✅ Frontend development (React)
✅ Database design (SQLite)
✅ API design and consumption
✅ Web scraping (BeautifulSoup)
✅ Responsive web design
✅ Web accessibility
✅ Error handling
✅ Logging and debugging
✅ Project documentation

---

## File Verification

Run the verification script to ensure all files exist:

```bash
bash SETUP.sh verify  # If available
# Or manually check FILE_VERIFICATION.txt
```

---

## Next Steps

1. **Start Here:** Read START_HERE.txt
2. **Quick Setup:** Follow QUICKSTART.md
3. **Backend Details:** Read backend/README.md
4. **Frontend Details:** Read frontend/README.md
5. **Deep Dive:** Study scraper.py and App.jsx
6. **Testing:** Follow testing.md
7. **Deployment:** Review backend/BACKEND_SETUP.md

---

## Support & Resources

### Documentation
- Django Docs: https://docs.djangoproject.com/
- DRF Docs: https://www.django-rest-framework.org/
- React Docs: https://react.dev
- BeautifulSoup Docs: https://www.crummy.com/software/BeautifulSoup/

### Tools
- Postman: Test APIs visually
- VS Code: Code editor
- Chrome DevTools: Browser debugging
- Lighthouse: Performance checking

---

## License

This project is provided as-is for educational and commercial use.

---

## Summary

This is a complete, production-ready full-stack application demonstrating modern web development best practices. Everything is included to get running in 5 minutes and deploy to production.

**Happy coding!** 🚀

See QUICKSTART.md to get started now.
