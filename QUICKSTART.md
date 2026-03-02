# QUICKSTART.md - 5 Minute Setup Guide

Get the Sports News Scraper running in 5 minutes!

## Prerequisites (2 minutes)

### Check Python
```bash
python --version  # Should be 3.9 or higher
```

### Check Node.js
```bash
node --version    # Should be 14 or higher
npm --version     # Should be 6 or higher
```

Not installed? Download from:
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/

## Backend Setup (2 minutes)

Open Terminal and run these commands in order:

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run database migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

✅ **Django running at:** http://localhost:8000

Look for: `Starting development server at http://localhost:8000/`

**Leave this terminal running!**

## Frontend Setup (1 minute)

Open a **NEW Terminal** and run:

```bash
# Navigate to frontend folder
cd frontend

# Create React app structure
npx create-react-app . --template minimal

# Install dependencies
npm install

# Start development server
npm start
```

✅ **React running at:** http://localhost:3000

The browser should automatically open. If not, visit http://localhost:3000

## Test It! (30 seconds)

1. Wait for React app to load
2. You should see "🏆 Sports Today"
3. Articles should display below
4. Click "🔄 Refresh" to get latest articles

## Troubleshooting

### Nothing is loading?

**In Backend Terminal, do you see:**
```
Starting development server at http://localhost:8000/
Quit the server with CONTROL-C.
```

If not:
```bash
# Make sure you're in backend folder
cd backend
python manage.py runserver
```

**In Frontend Terminal, do you see:**
```
Compiled successfully!
You can now view the app in the browser.
```

If not:
```bash
# Make sure you're in frontend folder
cd frontend
npm start
```

### Articles not showing?

1. Check http://localhost:8000/api/sports/today/ directly
   - Copy this URL into browser
   - You should see JSON with articles
   
2. If no JSON:
   - Check backend terminal for errors
   - Python version might be too old
   - Dependencies might not be installed

3. If JSON shows but articles don't appear in React app:
   - Open browser DevTools (F12)
   - Check Console tab for errors
   - Check Network tab - did it fetch from /api/sports/today/?

### "pip command not found"?

Python not installed. Download from: https://www.python.org/downloads/

### "npm command not found"?

Node.js not installed. Download from: https://nodejs.org/

### "ModuleNotFoundError: No module named 'django'"?

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows

# Then install again
pip install -r requirements.txt
```

### "CORS error in browser console"?

This is normal. Make sure:
1. Backend IS running on http://localhost:8000
2. Both servers are running (both terminals)
3. Try hard refresh: Ctrl+Shift+Delete (then reload)

### Port 3000 already in use?

```bash
# Use different port
PORT=3001 npm start
```

Then visit: http://localhost:3001

### Port 8000 already in use?

```bash
# Use different port
python manage.py runserver 8001
```

Then update frontend API URL in `frontend/App.jsx`:
Change: `http://localhost:8000/api/sports/today/`
To: `http://localhost:8001/api/sports/today/`

## What Each Terminal Should Show

### Backend Terminal
```
Starting development server at http://localhost:8000/
Quit the server with CONTROL-C.
```

### Frontend Terminal
```
Compiled successfully!

You can now view the app in the browser.

Local:   http://localhost:3000
```

## What You Should See

**Browser at http://localhost:3000:**

```
🏆 Sports Today
Latest headlines from CNN Sports

[🔄 Refresh button]

[Article 1]
Title: ...
📅 Mar 2, 2026 at 2:30 PM
Read on CNN →

[Article 2]
Title: ...
📅 Mar 2, 2026 at 1:15 PM
Read on CNN →
```

## Next Steps

1. ✅ Backend running?
2. ✅ Frontend running?
3. ✅ Seeing articles?

Great! Now:

- Read `README.md` for complete documentation
- Read `backend/README.md` for backend details
- Read `frontend/README.md` for frontend details
- Check `testing.md` for testing guide
- See `BACKEND_SETUP.md` for deployment options

## Pro Tips

**Faster setup next time:**
```bash
source backend/venv/bin/activate  # Reuse virtual environment
pip install -r backend/requirements.txt
cd backend && python manage.py runserver &  # Run in background
cd frontend && npm start
```

**Check API directly:**
```bash
# In another terminal
curl http://localhost:8000/api/sports/today/
```

**View database in admin:**
```bash
# Create admin user (in backend terminal)
python manage.py createsuperuser

# Visit http://localhost:8000/admin/
```

## That's It!

You now have a fully functional Sports News Scraper!

- Backend scrapes CNN Sports
- API serves articles as JSON
- Frontend displays beautiful UI
- Everything is responsive and accessible

Enjoy! 🎉

---

Need more help? See `README.md` or relevant `_SETUP.md` file
