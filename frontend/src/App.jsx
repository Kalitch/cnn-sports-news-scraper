import React, { useState, useEffect } from 'react';
import './App.css';

/**
 * Sports News App Component
 * 
 * Fetches sports articles from Django backend and displays them
 * in a responsive grid layout with loading, error, and empty states.
 */
function App() {
  // State management
  const [articles, setArticles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // pagination state
  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize] = useState(20); // articles per page
  const [totalCount, setTotalCount] = useState(0);
  const [nextUrl, setNextUrl] = useState(null);
  const [prevUrl, setPrevUrl] = useState(null);

  /**
   * Fetch articles from backend API
   * 
   * Makes a GET request to http://localhost:8000/api/sports/today/
   * and handles success/error states.
   */
  const fetchArticles = async (page = 1) => {
    setLoading(true);
    setError(null);

    const url = `http://localhost:8000/api/sports/today/?page=${page}&page_size=${pageSize}`;

    try {
      const response = await fetch(url);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // paginated response has results array
      setArticles(data.results || []);
      setTotalCount(data.count || 0);
      setNextUrl(data.next);
      setPrevUrl(data.previous);
      setCurrentPage(page);

    } catch (err) {
      console.error('Error fetching articles:', err);
      setError(
        err.message === 'Failed to fetch'
          ? 'Unable to connect to backend. Make sure Django server is running on http://localhost:8000'
          : `Error: ${err.message}`
      );
    } finally {
      setLoading(false);
    }
  };

  /**
   * Format ISO 8601 date string to readable format
   * Example: "2026-03-02T14:30:00Z" → "Mar 2, 2026 at 2:30 PM"
   */
  const formatDate = (dateString) => {
    try {
      const date = new Date(dateString);
      
      const options = {
        month: 'short',
        day: 'numeric',
        year: 'numeric',
        hour: 'numeric',
        minute: '2-digit',
        hour12: true,
        timeZone: 'UTC'
      };
      
      return new Intl.DateTimeFormat('en-US', options).format(date);
    } catch (err) {
      console.error('Error formatting date:', err);
      return dateString;
    }
  };

  /**
   * Fetch articles on component mount
   * This runs once when the component first loads
   */
  useEffect(() => {
    fetchArticles();
  }, []);

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="header-content">
          <h1 className="title">🏆 Sports Today</h1>
          <p className="subtitle">Latest headlines from CNN Sports</p>
        </div>
        <button 
          className="refresh-btn"
          onClick={() => fetchArticles(currentPage)}
          disabled={loading}
          aria-label="Refresh articles"
        >
          {loading ? '⏳ Loading...' : '🔄 Refresh'}
        </button>
      </header>

      {/* Main Content */}
      <main className="main-content">
        {/* Loading State */}
        {loading && !articles.length && (
          <div className="state-container loading-state">
            <div className="spinner"></div>
            <p>Loading today's sports news...</p>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="state-container error-state">
            <div className="error-icon">⚠️</div>
            <h2>Oops! Something went wrong</h2>
            <p className="error-message">{error}</p>
            <button 
              className="retry-btn"
              onClick={() => fetchArticles(currentPage)}
              disabled={loading}
            >
              Try Again
            </button>
          </div>
        )}

        {/* Empty State */}
        {!loading && !error && articles.length === 0 && (
          <div className="state-container empty-state">
            <div className="empty-icon">📰</div>
            <h2>No articles found</h2>
            <p>No sports articles published today. Check back later!</p>
            <button 
              className="retry-btn"
              onClick={() => fetchArticles(currentPage)}
            >
              Check Again
            </button>
          </div>
        )}

        {/* Articles Grid */}
        {!loading && !error && articles.length > 0 && (
          <>
            <div className="articles-grid">
              {articles.map((article, index) => (
                <article 
                  key={index}
                  className="article-card"
                  style={{ animationDelay: `${index * 50}ms` }}
                >
                  <div className="article-accent"></div>
                  {/* image if available */}
                  {article.image_url && (
                    <img
                      src={article.image_url}
                      alt=""
                      className="article-image"
                    />
                  )}
                  <div className="article-body">
                    <h3 className="article-title">
                      <a 
                        href={article.link}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        {article.title}
                      </a>
                    </h3>
                    
                    <div className="article-meta">
                      <time className="publication-date">
                        📅 {formatDate(article.publication_date)}
                      </time>
                    </div>
                    
                    <a 
                      href={article.link}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="read-more-link"
                    >
                      Read on CNN →
                    </a>
                  </div>
                </article>
              ))}
            </div>

            {/* Pagination Controls */}
            {totalCount > pageSize && (
              <div className="pagination">
                <button
                  onClick={() => fetchArticles(currentPage - 1)}
                  disabled={!prevUrl || loading}
                >
                  Previous
                </button>
                <span>
                  Page {currentPage} of {Math.ceil(totalCount / pageSize)}
                </span>
                <button
                  onClick={() => fetchArticles(currentPage + 1)}
                  disabled={!nextUrl || loading}
                >
                  Next
                </button>
              </div>
            )}
          </>
        )}
      </main>

      {/* Footer */}
      <footer className="footer">
        <p>&copy; 2026 Sports News Scraper. Data sourced from CNN Sports.</p>
      </footer>
    </div>
  );
}

export default App;
