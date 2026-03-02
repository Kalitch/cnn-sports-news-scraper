# Sports News Scraper - Frontend

Modern React application for displaying sports news articles from the Django backend.

## Overview

This frontend provides:
- Clean, responsive UI for viewing sports articles
- Real-time article fetching from the backend
- Beautiful card-based layout with smooth animations
- Comprehensive state management (loading, error, empty, success)
- Mobile-first responsive design
- Full accessibility support

## Features

✅ **React 18 Functional Components** - Modern hooks-based architecture
✅ **Plain CSS** - No frameworks or CSS-in-JS libraries
✅ **Responsive Design** - Works on mobile, tablet, desktop
✅ **Loading States** - Animated spinner during fetch
✅ **Error Handling** - User-friendly error messages with retry
✅ **Empty States** - Graceful message when no articles
✅ **Date Formatting** - Readable date display in local timezone
✅ **Smooth Animations** - Card fade-in and staggered effects
✅ **Accessibility** - WCAG compliant with keyboard support
✅ **Production Ready** - Optimized and minified builds

## Technology Stack

- **React** 18 - UI framework
- **React DOM** 18 - DOM rendering
- **Plain CSS** - Zero dependencies styling
- **Fetch API** - HTTP requests
- **Intl API** - Date localization

## Quick Start

```bash
cd frontend
npx create-react-app . --template minimal
npm install
npm start
```

Visit: `http://localhost:3000`

## Testing

The project includes unit tests using React Testing Library and Jest. A couple of example cases are
provided in `src/__tests__/App.test.jsx`.

Run the test suite with:

```bash
cd frontend
npm test
```

The command launches the CRA test runner in watch mode; press `a` to run all tests or
`q` to quit. Tests cover:

- Rendering of header and empty/error states
- Fetch call simulation via jest mocks

Expect output similar to:

```
PASS src/__tests__/App.test.jsx
  ✓ renders header and handles empty article list (35 ms)
  ✓ shows error message when fetch fails (45 ms)
```


## Component Architecture

### App Component

The main component handles:
- State management (articles, loading, error)
- API requests via `useEffect`
- Conditional rendering based on state
- Date formatting
- Event handlers

### Props & State

```javascript
// State
const [articles, setArticles] = useState([]);
const [loading, setLoading] = useState(false);
const [error, setError] = useState(null);
```

### Methods

- `fetchArticles()` - Fetches from http://localhost:8000/api/sports/today/
- `formatDate(dateString)` - Converts ISO dates to readable format

## CSS Structure

### Layout System

The CSS is organized into sections:

1. **Variables & Root** - Color palette, spacing, transitions
2. **Reset & General** - Base HTML styling
3. **App Layout** - Main container and sections
4. **Header** - Sticky header with title and buttons
5. **Articles Grid** - Responsive grid layout
6. **State Containers** - Loading, error, empty states
7. **Footer** - Bottom attribution
8. **Animations** - Keyframe animations
9. **Responsive** - Media queries for all devices
10. **Accessibility** - Focus states, reduced motion
11. **Print Styles** - Print-friendly layout

### Color Scheme

```css
--primary-color: #1a1a1a;    /* Dark background */
--secondary-color: #ff6b35;  /* Orange accent */
--accent-color: #f7931e;     /* Gold accent */
--text-dark: #2c3e50;        /* Dark text */
--text-light: #7f8c8d;       /* Light gray text */
--bg-light: #f5f6fa;         /* Light background */
--bg-white: #ffffff;         /* White background */
--error-color: #e74c3c;      /* Error red */
--success-color: #27ae60;    /* Success green */
```

### Responsive Breakpoints

- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: < 768px
- **Small Mobile**: < 480px

## API Integration

### Endpoint: GET /api/sports/today/

**Success Response (200):**
```json
[
  {
    "title": "Sports Headline",
    "link": "https://www.cnn.com/...",
    "publication_date": "2026-03-02T14:30:00Z"
  }
]
```

**Error Handling:**
- Network errors → User-friendly message
- Server errors (5xx) → Error state with retry
- Timeout → Connection message

## States

### Loading State
- Animated spinner
- "Loading today's sports news..." message
- No articles displayed

### Error State
- ⚠️ Error icon
- Error message
- "Try Again" button
- Red accent styling

### Empty State
- 📰 Empty icon
- "No articles found" message
- "Check Again" button
- Blue accent styling

### Success State
- Article cards in responsive grid
- Staggered fade-in animation
- Card hover lift effect
- Read more links

## Article Card

Each card displays:

- **Image** *(optional)* – thumbnail pulled from the article when available
- **Accent Bar** - Orange/gold gradient top border
- **Title** - Clickable article headline
- **Publication Date** - Formatted date and time
- **Read Link** - "Read on CNN →" link
- **Hover State** - Lifts up with shadow

## Date Formatting

ISO 8601 dates are converted to readable format:

```
Input:  "2026-03-02T14:30:00Z"
Output: "Mar 2, 2026 at 2:30 PM"
```

Uses `Intl.DateTimeFormat` for localization.

## Responsive Behavior

### Desktop (1200px+)
- Multi-column grid (3-4 columns)
- Full padding and spacing
- Sticky header visible

### Tablet (768-1199px)
- 2-3 column grid
- Reduced padding
- All features functional

### Mobile (<768px)
- Single column layout
- Reduced font sizes
- Stacked header
- Full-width refresh button
- Touch-friendly spacing

### Small Mobile (<480px)
- Extra reduced spacing
- Smaller fonts
- Optimized for thumb navigation

## Accessibility Features

- ✅ Semantic HTML (header, main, footer, article)
- ✅ ARIA labels on buttons
- ✅ Focus states on interactive elements
- ✅ Color contrast ratios meet WCAG AA
- ✅ Keyboard navigation support
- ✅ Reduced motion media query support
- ✅ Links with target="_blank" have rel="noopener noreferrer"

## Performance Optimizations

- Minimal JavaScript (< 10KB)
- CSS variables for fast theming
- Efficient event handling
- No unnecessary re-renders
- Optimized animations (GPU-accelerated)
- Cached API responses possible

## Building for Production

```bash
npm run build
```

Creates optimized build in `build/` folder:
- Minified JavaScript
- Optimized CSS
- Source maps
- Static asset optimization

### Production Checklist

- [ ] Update API URL to production backend
- [ ] Test on real devices
- [ ] Verify CORS settings
- [ ] Check performance (Lighthouse)
- [ ] Test offline behavior
- [ ] Verify mobile responsiveness
- [ ] Check accessibility (axe DevTools)

## Browser Compatibility

| Browser | Version | Support |
|---------|---------|---------|
| Chrome | 90+ | ✅ Full |
| Firefox | 88+ | ✅ Full |
| Safari | 14+ | ✅ Full |
| Edge | 90+ | ✅ Full |
| Mobile Safari | 12+ | ✅ Full |
| Chrome Mobile | Latest | ✅ Full |

## Project Files

| File | Purpose |
|------|---------|
| App.jsx | Main React component |
| App.css | All styling and layout |
| README.md | This file |
| FRONTEND_SETUP.md | Detailed setup guide |

## Customization Examples

### Change Primary Color
```css
:root {
  --primary-color: #000080; /* Navy blue */
}
```

### Add Loading Timeout
```javascript
const TIMEOUT = 15000; // 15 seconds
```

### Modify Grid Columns
```css
.articles-grid {
  grid-template-columns: repeat(4, 1fr);
}
```

### Change Refresh Text
```javascript
<button>{loading ? '⏳ Updating...' : '🔄 Refresh'}</button>
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Cannot connect to backend" | Start Django server on port 8000 |
| CORS errors | Check backend CORS_ALLOWED_ORIGINS |
| No articles shown | Check backend API response |
| Styling looks wrong | Clear browser cache (Ctrl+Shift+Delete) |
| Mobile layout broken | Check viewport meta tag in index.html |

## Future Enhancements

- Add article search/filter
- Implement pagination
- Add favorites/bookmarks
- Dark mode toggle
- Service worker for offline support
- Share article functionality
- Reading time estimates
- Article categorization

## Learning Resources

- [React Hooks](https://react.dev/reference/react)
- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [CSS Grid](https://css-tricks.com/snippets/css/complete-guide-grid/)
- [Responsive Design](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design)
- [Web Accessibility](https://www.w3.org/WAI/WCAG21/quickref/)

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check browser console for errors
2. Verify backend is running
3. Review FRONTEND_SETUP.md
4. Check API response format
5. Test with curl or Postman
