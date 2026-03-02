# Frontend Setup Guide

Complete setup and customization guide for the React frontend.

## Prerequisites

- Node.js 14+ or higher
- npm or yarn package manager
- A code editor (VS Code recommended)

## Quick Start

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Create React App Structure

If starting fresh, Create React App will set this up:

```bash
npx create-react-app . --template minimal
```

Or manually create:
```
src/
├── App.jsx
├── App.css
├── index.jsx
└── index.css
```

### 3. Install Dependencies

```bash
npm install
```

### 4. Start Development Server

```bash
npm start
```

The frontend will be available at `http://localhost:3000`

The app will automatically open in your default browser.

## Project Structure

```
frontend/
├── src/
│   ├── App.jsx                 # Main React component
│   ├── App.css                 # Complete CSS styling
│   ├── index.jsx               # React entry point
│   └── index.css               # Global styles (minimal)
├── public/
│   ├── index.html              # HTML entry point
│   └── favicon.ico             # Browser tab icon
├── package.json                # Dependencies and scripts
├── FRONTEND_SETUP.md           # This file
├── README.md                   # Frontend overview
└── .gitignore                  # Git ignore rules
```

## API Configuration

The frontend fetches from: `http://localhost:8000/api/sports/today/`

To change the backend URL, edit in `App.jsx`:

```javascript
const response = await fetch('http://YOUR_BACKEND_URL/api/sports/today/');
```

## Features

### State Management

- **articles** - Array of article objects
- **loading** - Boolean indicating fetch in progress
- **error** - Error message string or null

### Components

- **Header** - Sticky header with title and refresh button
- **Main Content** - Articles grid or state messages
- **Footer** - Copyright information

### States

- **Loading** - Animated spinner with message
- **Error** - Red error box with retry button
- **Empty** - Friendly message when no articles
- **Success** - Grid of article cards

### Responsive Design

- **Desktop (1200px+)** - Multi-column grid
- **Tablet (768-1199px)** - 2-3 column layout
- **Mobile (<768px)** - Single column, full width

## Customization

### Change Colors

Edit CSS variables in `App.css`:

```css
:root {
  --primary-color: #1a1a1a;
  --secondary-color: #ff6b35;
  --accent-color: #f7931e;
  /* ... more colors ... */
}
```

### Adjust Grid Layout

Change grid columns in `App.css`:

```css
.articles-grid {
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
}
```

### Modify Header

Edit header content in `App.jsx`:

```javascript
<h1 className="title">Your Custom Title</h1>
```

### Change Date Format

Modify `formatDate()` function in `App.jsx`:

```javascript
const formatDate = (dateString) => {
  // Customize date formatting here
};
```

## Building for Production

### Create Optimized Build

```bash
npm run build
```

This creates a `build/` folder with optimized production files.

### Deploy to Production

#### Option 1: GitHub Pages
```bash
npm install --save-dev gh-pages
```

Add to `package.json`:
```json
{
  "homepage": "https://yourusername.github.io/project-name",
  "scripts": {
    "predeploy": "npm run build",
    "deploy": "gh-pages -d build"
  }
}
```

Deploy:
```bash
npm run deploy
```

#### Option 2: Netlify
1. Create account at netlify.com
2. Connect GitHub repository
3. Netlify automatically builds and deploys

#### Option 3: Vercel
1. Create account at vercel.com
2. Import project
3. Vercel handles deployment automatically

#### Option 4: Traditional Hosting
1. Build: `npm run build`
2. Upload `build/` folder to your server
3. Configure server to serve `index.html`

## Environment Variables

Create `.env` file for API configuration:

```
REACT_APP_API_URL=http://localhost:8000
REACT_APP_API_TIMEOUT=10000
```

Use in code:
```javascript
const API_URL = process.env.REACT_APP_API_URL;
```

## Performance Optimization

### Code Splitting
```javascript
const ArticleList = React.lazy(() => import('./ArticleList'));
```

### Memoization
```javascript
const MemoizedArticle = React.memo(Article);
```

### Virtual Scrolling
For large article lists, consider react-window.

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS 12+, Android 6+)

## Accessibility

- ✅ Semantic HTML
- ✅ ARIA labels
- ✅ Keyboard navigation
- ✅ Focus states
- ✅ Color contrast
- ✅ Reduced motion support

## Testing

### Manual Testing

1. **Load Test** - Verify app loads without errors
2. **API Test** - Check backend connection works
3. **Responsive Test** - Test on multiple screen sizes
4. **Error Test** - Disconnect backend, verify error state
5. **Empty Test** - Check empty state display

### Automated Testing

Install testing library:
```bash
npm install --save-dev @testing-library/react @testing-library/jest-dom
```

Create `App.test.jsx`:
```javascript
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders app title', () => {
  render(<App />);
  const title = screen.getByText(/Sports Today/i);
  expect(title).toBeInTheDocument();
});
```

Run tests:
```bash
npm test
```

### Docker Support

A Dockerfile is included for building a static production bundle. The
root-level `docker-compose.yml` can build and serve both frontend and backend.

To build the frontend container alone:

```bash
docker-compose build frontend
```

To run the full stack:

```bash
docker-compose up
```

The frontend will be available on port 3000.

### Automated Testing

Install testing library:
```bash
npm install --save-dev @testing-library/react @testing-library/jest-dom
```

Create `App.test.jsx`:
```javascript
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders app title', () => {
  render(<App />);
  const title = screen.getByText(/Sports Today/i);
  expect(title).toBeInTheDocument();
});
```

Run tests:
```bash
npm test
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `npm command not found` | Install Node.js from nodejs.org |
| `React not found` | Run `npm install` |
| `CORS errors in browser` | Make sure backend has CORS enabled |
| `Cannot GET /` | Use `npm start` to run dev server |
| `Module not found` | Check import paths and file names |
| `Port 3000 already in use` | Kill process or use `PORT=3001 npm start` |

## Performance Tips

1. **Lazy load images** - Use loading="lazy"
2. **Optimize bundle** - Run `npm run build` and check size
3. **Use production mode** - NODE_ENV=production
4. **Enable gzip compression** - Configure server
5. **Cache assets** - Use service workers

## Debugging

### Browser DevTools

Press F12 to open:
- **Console** - Check for errors
- **Network** - Monitor API calls
- **Performance** - Profile app speed
- **React DevTools** - Inspect components

### React Strict Mode

Already enabled in development, shows issues early:
```javascript
<React.StrictMode>
  <App />
</React.StrictMode>
```

## Dependencies

The frontend uses only React (no frameworks):

- React 18 - UI library
- React DOM 18 - DOM rendering

No other npm packages required for core functionality.

Optional packages:
- `axios` - Better HTTP client
- `react-router-dom` - Routing
- `react-query` - Data fetching
- `zustand` - State management

## Further Learning

- [React Documentation](https://react.dev)
- [MDN Web Docs](https://developer.mozilla.org)
- [CSS-Tricks](https://css-tricks.com)
- [Web Accessibility](https://www.w3.org/WAI/)

## Support

For issues:
1. Check browser console for errors
2. Verify backend is running
3. Check CORS configuration
4. Review API response format
5. Check network tab in DevTools
