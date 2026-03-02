# testing.md - Testing Guide

Complete guide for testing the Sports News Scraper application.

## Table of Contents

- [Overview](#overview)
- [Pre-Testing Setup](#pre-testing-setup)
- [API Testing](#api-testing)
- [Frontend Testing](#frontend-testing)
- [Responsive Design Testing](#responsive-design-testing)
- [Error State Testing](#error-state-testing)
- [Performance Testing](#performance-testing)
- [Browser Compatibility](#browser-compatibility)
- [Debugging](#debugging)
- [Manual Test Cases](#manual-test-cases)
- [Troubleshooting](#troubleshooting)

---

## Overview

Testing ensures the application works correctly across all components:

1. **API Layer** - Backend REST endpoint
2. **Frontend Layer** - React component rendering
3. **Integration** - Both components working together
4. **User Experience** - Responsive design and error handling
5. **Performance** - Loading times and efficiency

---

## Pre-Testing Setup

### Required

Both servers must be running:

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python manage.py runserver
```

Should show:
```
Starting development server at http://localhost:8000/
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

Should show:
```
Compiled successfully!
Local:   http://localhost:3000
```

### Tools You'll Need

- **curl** - Command-line HTTP testing
- **Postman** - GUI API testing
- **Browser DevTools** - Inspect elements, console
- **Network Tab** - Monitor API calls
- **Console Tab** - See JavaScript errors

---

## API Testing

### Test 1: Endpoint Exists

**Objective:** Verify API endpoint responds

**Test 1a - Using curl:**
```bash
curl -v http://localhost:8000/api/sports/today/
```

**Expected Output:**
```
< HTTP/1.1 200 OK
< Content-Type: application/json
[
  {
    "title": "...",
    "link": "https://...",
    "publication_date": "2026-03-02T..."
  }
]
```

**Test 1b - Using Python:**
```python
import requests

response = requests.get('http://localhost:8000/api/sports/today/')
print(f"Status: {response.status_code}")
print(f"Content-Type: {response.headers['content-type']}")
print(f"Data: {response.json()}")
```

**Expected:**
- Status code: 200
- Content-Type: application/json
- Data is a list of articles

### Test 2: Response Format

**Objective:** Verify JSON structure is correct

**Test:**
```bash
curl http://localhost:8000/api/sports/today/ | python -m json.tool
```

**Expected Response:**
```json
[
  {
    "title": "string",
    "link": "string (URL)",
    "publication_date": "string (ISO 8601)"
  }
]
```

**Validation:**
- [ ] Array is valid JSON
- [ ] Each item has title (string)
- [ ] Each item has link (valid URL)
- [ ] Each item has publication_date (ISO 8601 format like "2026-03-02T14:30:00Z")

### Test 3: Data Quality

**Objective:** Verify articles have valid content

**Test using Python:**
```python
import requests
from datetime import datetime

response = requests.get('http://localhost:8000/api/sports/today/')
articles = response.json()

for i, article in enumerate(articles):
    print(f"\nArticle {i+1}:")
    
    # Check title
    assert article['title'], "Title is empty!"
    assert len(article['title']) > 5, "Title too short"
    print(f"  ✓ Title: {article['title'][:50]}...")
    
    # Check link
    assert article['link'].startswith('http'), "Link not a URL!"
    print(f"  ✓ Link: {article['link'][:60]}...")
    
    # Check date
    try:
        date = datetime.fromisoformat(article['publication_date'].replace('Z', '+00:00'))
        print(f"  ✓ Date: {date}")
    except:
        print(f"  ✗ Date format invalid: {article['publication_date']}")
```

**Expected:**
- All titles are non-empty and reasonable length
- All links are valid URLs
- All dates parse correctly as ISO 8601
- No missing fields

### Test 4: Using Postman

1. Open Postman
2. New Request → GET
3. URL: http://localhost:8000/api/sports/today/
4. Click Send
5. Verify:
   - Status 200
   - Body shows JSON array
   - Response time displays

---

## Frontend Testing

### Test 1: App Loads

**Objective:** Verify frontend renders without errors

**Steps:**
1. Open http://localhost:3000 in browser
2. Wait for page to load
3. Check page

**Verify:**
- [ ] Page loads (no white/blank screen)
- [ ] "🏆 Sports Today" heading visible
- [ ] "Latest headlines from CNN Sports" subtitle visible
- [ ] Refresh button is visible
- [ ] No red error boxes
- [ ] Browser tab title shows app name

### Test 2: Articles Display

**Objective:** Verify articles are fetched and displayed

**Steps:**
1. Wait 10-15 seconds for articles to load
2. Observe page

**Verify:**
- [ ] Articles appear in cards
- [ ] Each card shows:
  - [ ] Article title (clickable)
  - [ ] Publication date (formatted like "Mar 2, 2026 at 2:30 PM")
  - [ ] "Read on CNN →" link
- [ ] Cards are in a grid layout (multiple columns on desktop)
- [ ] No error messages displayed

**Expected Display:**
```
🏆 Sports Today
Latest headlines from CNN Sports                    [🔄 Refresh]

┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐
│ Article Title 1     │  │ Article Title 2     │  │ Article Title 3     │
│ 📅 Mar 2, 2026...   │  │ 📅 Mar 2, 2026...   │  │ 📅 Mar 2, 2026...   │
│ Read on CNN →       │  │ Read on CNN →       │  │ Read on CNN →       │
└─────────────────────┘  └─────────────────────┘  └─────────────────────┘
```

### Test 3: Loading State

**Objective:** Verify loading spinner shows during fetch

**Steps:**
1. Open http://localhost:3000
2. Watch for loading state while articles fetch
3. (Optional: Slow down network in Chrome DevTools to see it longer)

**Verify:**
- [ ] Spinner appears initially
- [ ] "Loading today's sports news..." message shows
- [ ] Spinner animates (spins smoothly)
- [ ] Loading state clears after articles load

### Test 4: Refresh Button

**Objective:** Verify refresh fetches new articles

**Steps:**
1. Wait for articles to load
2. Click refresh button
3. Observe loading state and new results

**Verify:**
- [ ] Refresh button text changes to "Loading..."
- [ ] Spinner appears briefly
- [ ] Articles reload (original 10-15 second delay)
- [ ] Button returns to "Refresh" state

### Test 5: Article Links Work

**Objective:** Verify clicking article opens CNN

**Steps:**
1. Find an article card
2. Click article title
3. Observe new tab

**Verify:**
- [ ] Opens in new tab (not same window)
- [ ] URL is valid CNN.com link
- [ ] Article page loads on CNN

---

## Responsive Design Testing

### Test 1: Desktop Layout (1200px+)

**Steps:**
1. Set browser to full width (1200px+)
2. Go to http://localhost:3000
3. Wait for articles to load

**Verify:**
- [ ] Header is full width
- [ ] Articles display in 3-4 column grid
- [ ] Cards are evenly spaced
- [ ] Title font is large (readable from distance)
- [ ] All content fits without horizontal scroll

### Test 2: Tablet Layout (768px-1199px)

**Steps:**
1. Resize browser to 768-1199px width
2. Go to http://localhost:3000

**Verify:**
- [ ] Articles display in 2-3 column grid
- [ ] Cards stack nicely
- [ ] No horizontal scrolling
- [ ] All buttons are clickable
- [ ] Text is readable

### Test 3: Mobile Layout (<768px)

**Steps:**
1. Resize browser to <768px (e.g., 375px for iPhone)
2. Go to http://localhost:3000

**Verify:**
- [ ] Articles display in single column
- [ ] Cards are full width
- [ ] Header stacks vertically
- [ ] Refresh button is full width
- [ ] Touch targets are large enough (>44px)
- [ ] Text is readable without zooming
- [ ] Padding is appropriate for mobile

**Using Chrome DevTools:**
1. Press F12 to open DevTools
2. Click device toolbar icon (phone icon)
3. Select a device: iPhone 12, Google Pixel, etc.
4. Verify layout as described above

### Test 4: Different Screen Sizes

Test on these breakpoints:

| Screen Size | Device | Test |
|------------|--------|------|
| 1920x1080 | Desktop | 3-4 columns |
| 1366x768 | Laptop | 3 columns |
| 1024x768 | iPad | 2 columns |
| 768x1024 | iPad (portrait) | 1-2 columns |
| 580x800 | Tablet | 1-2 columns |
| 375x667 | iPhone | 1 column |
| 320x568 | iPhone SE | 1 column |

---

## Error State Testing

### Test 1: Backend Offline

**Objective:** Verify error handling when backend is down

**Steps:**
1. Stop backend server (Ctrl+C in backend terminal)
2. Go to http://localhost:3000
3. Click refresh button
4. Observe error state

**Verify:**
- [ ] Error message appears
- [ ] Message indicates backend connection issue
- [ ] "Try Again" button is visible
- [ ] No CORS errors in console
- [ ] Clicking "Try Again" attempts to reconnect

**Expected Error Message:**
```
⚠️ Oops! Something went wrong
Unable to connect to backend. Make sure Django server is running on http://localhost:8000
[Try Again]
```

**Recovery:**
1. Restart backend server
2. Click "Try Again"
3. Articles should load successfully

### Test 2: Invalid API Response

**Objective:** Verify handling of malformed data

**Steps:**
1. (Manually modify backend response in code - optional)
2. Return invalid JSON
3. Observe frontend behavior

**Verify:**
- [ ] Error state shows
- [ ] Error message is helpful
- [ ] App doesn't crash
- [ ] User can retry

### Test 3: No Articles Found

**Objective:** Verify empty state message

**Steps:**
1. (This is rare with CNN Sports, but test if you modify scraper)
2. Modify scraper to return empty array
3. Go to http://localhost:3000

**Verify:**
- [ ] "No articles found" message appears
- [ ] Friendly icon/message
- [ ] "Check Again" button is available

---

## Performance Testing

### Test 1: Load Time

**Objective:** Measure time to first article load

**Steps:**
1. Open Chrome DevTools (F12)
2. Click Network tab
3. Go to http://localhost:3000
4. Observe waterfall chart

**Timing Breakdown:**
- HTML load: < 100ms
- React bundle: < 500ms
- CSS parse: < 50ms
- API call: ~10-15s (CNN scraping)
- Total: ~10-15 seconds

**Verify:**
- [ ] First paint: < 1s
- [ ] API call: ~10s
- [ ] Complete load: ~10-15s

### Test 2: Network Activity

**Steps:**
1. F12 → Network tab
2. Reload page
3. View network waterfall

**Verify:**
- [ ] 1 GET request to /api/sports/today/
- [ ] Response size: ~5-10KB
- [ ] Response time: ~10s
- [ ] No failed requests

### Test 3: Performance Timeline

**Steps:**
1. F12 → Performance tab
2. Click Record
3. Wait for page to fully load
4. Click Stop
5. Review timeline

**Verify:**
- [ ] No red bars (errors)
- [ ] Scripting < 100ms
- [ ] Rendering < 50ms
- [ ] Painting < 50ms

### Test 4: Bundle Size

**Steps:**
```bash
cd frontend
npm run build
```

**Verify:**
- [ ] Build succeeds
- [ ] Final bundle < 200KB gzipped
- [ ] No warnings about bundle size

---

## Browser Compatibility

Test on multiple browsers:

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | Latest | ✅ Full support |
| Firefox | Latest | ✅ Full support |
| Safari | 14+ | ✅ Full support |
| Edge | Latest | ✅ Full support |
| Mobile Safari | iOS 12+ | ✅ Full support |
| Chrome Mobile | Latest | ✅ Full support |

**Testing Steps:**

For each browser:
1. Open http://localhost:3000
2. Wait for articles to load
3. Click refresh
4. Click article link
5. Resize window
6. Open DevTools console (check for errors)

**Verify:**
- [ ] Articles display correctly
- [ ] No JavaScript errors
- [ ] Responsive design works
- [ ] Links open correctly
- [ ] Layout looks good

---

## Debugging

### Browser Console (F12)

**Check for errors:**
```javascript
// In Console tab:
// You should see no error messages
// Red errors are problems
// Yellow warnings are usually fine
```

**Common errors and solutions:**

| Error | Solution |
|-------|----------|
| CORS error | Verify backend CORS settings |
| Network error | Check if backend is running |
| TypeError | Check App.jsx for undefined variables |
| Module not found | Verify imports are correct |

### Browser Network Tab (F12)

**Check API call:**
1. F12 → Network tab
2. Click filter: XHR (shows API calls)
3. Look for GET request to /api/sports/today/

**Verify:**
- [ ] Request is GET
- [ ] Status is 200
- [ ] Response is valid JSON
- [ ] Response time ~10-15 seconds

### Backend Logs

**Check backend errors:**
```bash
# Terminal running Django:
# Look for ERROR or WARNING messages
# Scroll up to see full stack traces
```

**Also check:**
```bash
tail -f backend/logs/django.log
```

### React DevTools

**Install React DevTools Chrome extension:**
1. Add extension from Chrome Web Store
2. Open http://localhost:3000
3. F12 → React tab
4. Inspect component tree

**Check:**
- [ ] App component exists
- [ ] State shows: articles[], loading, error
- [ ] Props are passed correctly

---

## Manual Test Cases

### Test Case 1: Happy Path

**Scenario:** Normal user flow

**Steps:**
1. Open http://localhost:3000
2. Wait for articles to load
3. See articles displayed
4. Click "Read on CNN →" link
5. Article opens in new tab on CNN.com
6. Go back and click Refresh
7. Articles reload

**Expected:**
- ✅ Everything works smoothly
- ✅ No errors
- ✅ All articles display
- ✅ Links work

**Result:** [ ] PASS [ ] FAIL

### Test Case 2: Error Recovery

**Scenario:** Backend temporarily unavailable

**Steps:**
1. Open http://localhost:3000
2. Wait for articles (might already be loaded)
3. Stop backend server
4. Refresh page (Ctrl+R)
5. See error state
6. Start backend again
7. Click "Try Again"
8. Articles load

**Expected:**
- ✅ Error message clear
- ✅ Retry button available
- ✅ Can recover when backend is back

**Result:** [ ] PASS [ ] FAIL

### Test Case 3: Mobile Responsiveness

**Scenario:** User on mobile device

**Steps:**
1. Open DevTools (F12)
2. Click device toolbar (mobile icon)
3. Select iPhone 12 or similar
4. Go to http://localhost:3000
5. Scroll articles vertically
6. Tap article to open link
7. Tap refresh button
8. Verify everything is touch-friendly

**Expected:**
- ✅ Single column layout
- ✅ Touch targets > 44px
- ✅ No horizontal scroll
- ✅ Readable text

**Result:** [ ] PASS [ ] FAIL

### Test Case 4: Date Formatting

**Scenario:** Check date display

**Steps:**
1. Open http://localhost:3000
2. Look at article dates
3. Compare with current date

**Verify Dates:**
- [ ] Format is readable (e.g., "Mar 2, 2026 at 2:30 PM")
- [ ] All dates are from today (match current date)
- [ ] Times make sense
- [ ] No timezone issues

**Result:** [ ] PASS [ ] FAIL

### Test Case 5: Empty Content Handling

**Scenario:** Edge cases

**Steps:**
1. Check article with very long title
2. Check article with very short title
3. Check article URL is clickable even if truncated
4. Verify date always displays correctly

**Expected:**
- ✅ Long titles wrap to multiple lines
- ✅ Short titles still look good
- ✅ Links always clickable
- ✅ Dates format correctly

**Result:** [ ] PASS [ ] FAIL

### Test Case 6: Multiple Rapid Clicks

**Scenario:** User clicks refresh multiple times quickly

**Steps:**
1. Click refresh button 5 times rapidly
2. Observe behavior
3. Wait for all requests to complete

**Expected:**
- ✅ App doesn't crash
- ✅ Final articles are correct
- ✅ No UI glitches

**Result:** [ ] PASS [ ] FAIL

---

## Troubleshooting

### "No articles are showing"

1. **Check backend is running:**
   ```bash
   curl http://localhost:8000/api/sports/today/
   ```
   Should return JSON.

2. **Check browser console (F12):**
   Look for error messages. 
   - CORS error? Check Django CORS settings
   - Network error? Backend might not be running
   - Parse error? API response format might be wrong

3. **Check network tab (F12):**
   - Did GET request to /api/sports/today/ happen?
   - What status code? (200 = OK, 500 = error, 0 = can't connect)
   - Is response valid JSON?

4. **Check backend logs:**
   Look at terminal running Django for errors.

### "CORS error in console"

**Error looks like:**
```
Access to XMLHttpRequest at 'http://localhost:8000/...' has been blocked by CORS policy
```

**Solutions:**

1. Make sure backend is running on http://localhost:8000
2. Check CORS settings in backend/django_project/settings.py:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:3000",
       "http://127.0.0.1:3000",
   ]
   ```
3. Restart backend server
4. Hard refresh browser: Ctrl+Shift+Delete (or Cmd+Shift+Delete)

### "Port already in use"

**Backend (port 8000):**
```bash
# Try different port
python manage.py runserver 8001
```

Then update frontend API URL in App.jsx.

**Frontend (port 3000):**
```bash
PORT=3001 npm start
```

### "ModuleNotFoundError"

**Solution:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### "Command not found (npm/node)"

**Solution:**
Install Node.js from https://nodejs.org/

### "Spinner shows but never completes"

1. Check browser console for errors
2. Check backend logs for scraping errors
3. Verify CNN.com is accessible: ```bash
   curl http://www.cnn.com/sport
   ```
4. Try restarting backend
5. Increase timeout in settings.py

---

## Quick Test Checklist

Use this for quick testing:

```
API Testing:
  [ ] curl http://localhost:8000/api/sports/today/ returns JSON
  [ ] Response status is 200
  [ ] JSON has title, link, publication_date fields

Frontend Testing:
  [ ] http://localhost:3000 loads
  [ ] "Sports Today" heading visible
  [ ] Articles display after 10-15 seconds
  [ ] No error messages

Interaction Testing:
  [ ] Refresh button works
  [ ] Article links open in new tab
  [ ] Dates are formatted nicely

Responsive Testing:
  [ ] Desktop (1200+): 3-4 columns
  [ ] Tablet (768+): 2 columns
  [ ] Mobile (<768): 1 column
  [ ] All layouts look good

Error Testing:
  [ ] Stop backend, see error message
  [ ] Click retry, get error until backend starts
  [ ] Start backend, click retry, works again

Performance Testing:
  [ ] Initial load: ~15 seconds (includes scraping)
  [ ] Refresh: ~10 seconds
  [ ] No 500 errors
  [ ] No console errors
```

---

That's it! You now have a complete testing guide. Happy testing! 🎉
