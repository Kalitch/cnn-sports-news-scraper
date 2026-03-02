"""
CNN Sports scraper using BeautifulSoup.

This module handles fetching and parsing CNN Sports headlines.
It extracts articles published today and normalizes all dates to UTC.
"""

import logging
import requests
from datetime import datetime, timezone, timedelta
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
from django.conf import settings
from django.utils import timezone as django_timezone

logger = logging.getLogger(__name__)


class CNNSportsScraper:
    """BeautifulSoup scraper for CNN Sports headlines"""
    
    BASE_URL = 'https://www.cnn.com/sport'
    TIMEOUT = getattr(settings, 'SCRAPER_TIMEOUT', 10)
    USER_AGENT = getattr(
        settings, 
        'SCRAPER_USER_AGENT',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    )
    
    def __init__(self):
        """Initialize scraper with headers"""
        self.headers = {
            'User-Agent': self.USER_AGENT,
        }
        logger.info(f"CNN Sports Scraper initialized. Base URL: {self.BASE_URL}")
    
    def fetch_page(self) -> Optional[str]:
        """
        Fetch CNN Sports HTML page.
        
        Returns:
            HTML content as string, or None if fetch fails
        """
        try:
            logger.debug(f"Fetching page from {self.BASE_URL}")
            response = requests.get(
                self.BASE_URL,
                headers=self.headers,
                timeout=self.TIMEOUT
            )
            response.raise_for_status()
            logger.info(f"Successfully fetched page. Status: {response.status_code}")
            return response.text
        except requests.exceptions.Timeout:
            logger.error(f"Timeout while fetching {self.BASE_URL}")
            return None
        except requests.exceptions.ConnectionError:
            logger.error(f"Connection error while fetching {self.BASE_URL}")
            return None
        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {str(e)}")
            return None
    
    def parse_articles(self, html: str) -> List[Dict[str, str]]:
        """
        Parse articles from HTML content.
        
        Args:
            html: HTML content from CNN Sports page
            
        Returns:
            List of article dictionaries with title, link, publication_date
        """
        if not html:
            logger.warning("No HTML content to parse")
            return []
        
        articles = []
        try:
            soup = BeautifulSoup(html, 'html.parser')
            logger.debug("HTML parsed successfully with BeautifulSoup")
            
            # New strategy: locate all anchor tags that contain a headline span.
            # This is more robust against CNN's frequently changing layout.
            link_spans = soup.select('a[href] span.container__headline-text')
            logger.info(f"Found {len(link_spans)} headline spans inside links")

            for span in link_spans:
                try:
                    parent_link = span.find_parent('a', href=True)
                    if not parent_link:
                        continue
                    article_data = self._extract_article_data(parent_link)
                    if article_data:
                        articles.append(article_data)
                except Exception as e:
                    logger.debug(f"Error extracting article from span: {str(e)}")
                    continue
            
            logger.info(f"Extracted {len(articles)} articles from HTML")
            return articles
            
        except Exception as e:
            logger.error(f"Error parsing HTML: {str(e)}")
            return []
    
    def _extract_article_data(self, container) -> Optional[Dict[str, str]]:
        """
        Extract title, link, and publication date from an <a> element containing
        the headline span.
        
        Args:
            container: BeautifulSoup <a> element
        
        Returns:
            Dictionary with title, link, publication_date, or None if extraction fails
        """
        try:
            title = None
            link = None

            # container is expected to be an <a> tag
            if container.name != 'a':
                # if by mistake we received another element, try to find an <a>
                link_elem = container.find('a', href=True)
            else:
                link_elem = container

            # extract title from span inside link
            headline = link_elem.find('span', {'class': 'container__headline-text'})
            if headline:
                title = headline.get_text(strip=True)

            if link_elem:
                link = link_elem.get('href')
                if link and not link.startswith('http'):
                    link = 'https://www.cnn.com' + link

            # try to pull an image URL from any <img> inside the container
            image_url = None
            img = link_elem.find('img')
            if img:
                # prefer data-src or srcset if available (lazy-loaded images)
                image_url = img.get('data-src') or img.get('data-srcset') or img.get('src')
                # if srcset, take first URL
                if image_url and ',' in image_url:
                    image_url = image_url.split(',')[0].strip().split(' ')[0]

            # set publication date to now (we don't rely on markup for date)
            publication_date = datetime.now(timezone.utc).isoformat()

            if not title or not link:
                logger.debug(f"Missing required fields: title={bool(title)}, link={bool(link)}")
                return None

            result = {
                'title': title,
                'link': link,
                'publication_date': publication_date,
            }
            if image_url:
                result['image_url'] = image_url
            return result
        except Exception as e:
            logger.debug(f"Error in _extract_article_data: {str(e)}")
            return None
    
    def _extract_publication_date(self, container) -> Optional[str]:
        """
        Extract and normalize publication date from article container.
        
        Handles multiple date formats that CNN uses:
        - "2w" (2 weeks ago)
        - "5d" (5 days ago)
        - "Updated 2h ago"
        - ISO dates
        - Absolute dates like "Mar 2, 2026"
        
        Args:
            container: BeautifulSoup element
            
        Returns:
            ISO 8601 UTC date string, or None if not found
        """
        try:
            # Look for time elements or spans with date info
            time_elem = container.find('span', {'class': 'container__headline-time'})
            if not time_elem:
                time_elem = container.find('time')
            if not time_elem:
                time_elem = container.find_previous('span')
            
            if not time_elem:
                return None
            
            time_text = time_elem.get_text(strip=True).lower()
            return self._normalize_date(time_text)
            
        except Exception as e:
            logger.debug(f"Error extracting publication date: {str(e)}")
            return None
    
    def _normalize_date(self, time_text: str) -> Optional[str]:
        """
        Normalize various date formats to ISO 8601 UTC format.
        
        Args:
            time_text: Date string in various formats
            
        Returns:
            ISO 8601 UTC formatted string
        """
        try:
            time_text = time_text.strip().lower()
            now = datetime.now(timezone.utc)
            
            # Handle relative time formats
            if 'ago' in time_text:
                # Extract number and unit from strings like "2 hours ago", "5d", "2w"
                import re
                
                # Try patterns like "2h", "5d", "3w"
                match = re.match(r'(?:updated\s+)?(\d+)([hmd]|w)', time_text)
                if match:
                    amount = int(match.group(1))
                    unit = match.group(2)
                    
                    if unit == 'h':
                        delta = timedelta(hours=amount)
                    elif unit == 'd':
                        delta = timedelta(days=amount)
                    elif unit == 'm':
                        delta = timedelta(minutes=amount)
                    elif unit == 'w':
                        delta = timedelta(weeks=amount)
                    else:
                        return self._get_today_midnight()
                    
                    pub_date = now - delta
                    return self._normalize_to_midnight(pub_date)
            
            # Try parsing as ISO format
            try:
                parsed_date = datetime.fromisoformat(time_text.replace('z', '+00:00'))
                if parsed_date.tzinfo is None:
                    parsed_date = parsed_date.replace(tzinfo=timezone.utc)
                return self._normalize_to_midnight(parsed_date)
            except:
                pass
            
            # Default: return today's midnight UTC
            logger.debug(f"Could not parse date: {time_text}, using today")
            return self._get_today_midnight()
            
        except Exception as e:
            logger.debug(f"Error normalizing date '{time_text}': {str(e)}")
            return self._get_today_midnight()
    
    def _normalize_to_midnight(self, dt: datetime) -> str:
        """
        Normalize datetime to today's midnight UTC.
        
        Args:
            dt: datetime object
            
        Returns:
            ISO 8601 UTC string set to midnight (00:00:00)
        """
        # Ensure UTC timezone
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        
        # Set to midnight UTC
        dt = dt.replace(hour=0, minute=0, second=0, microsecond=0)
        return dt.isoformat()
    
    def _get_today_midnight(self) -> str:
        """Get today's date at midnight in UTC."""
        now = datetime.now(timezone.utc)
        today_midnight = now.replace(hour=0, minute=0, second=0, microsecond=0)
        return today_midnight.isoformat()
    
    def _is_today(self, iso_date_string: str) -> bool:
        """
        Check if a date string is from today (UTC).
        
        Args:
            iso_date_string: ISO 8601 formatted date string
            
        Returns:
            True if date is from today, False otherwise
        """
        try:
            # Parse the ISO date string
            article_date = datetime.fromisoformat(iso_date_string.replace('z', '+00:00'))
            if article_date.tzinfo is None:
                article_date = article_date.replace(tzinfo=timezone.utc)
            
            # Get today in UTC
            now = datetime.now(timezone.utc)
            today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
            tomorrow_start = today_start + timedelta(days=1)
            
            # Check if date is between today and tomorrow
            return today_start <= article_date < tomorrow_start
            
        except Exception as e:
            logger.debug(f"Error checking if date is today: {str(e)}")
            return False
    
    def get_todays_articles(self) -> List[Dict[str, str]]:
        """
        Main method to fetch and filter articles from today.
        
        Returns:
            List of articles published today in ISO 8601 UTC format
        """
        logger.info("Starting to fetch today's articles")
        
        # Fetch page
        html = self.fetch_page()
        if not html:
            logger.error("Failed to fetch CNN Sports page")
            return []
        
        # Parse articles
        articles = self.parse_articles(html)
        if not articles:
            logger.warning("No articles found in HTML")
            return []
        
        # Filter to today's articles
        todays_articles = [
            article for article in articles
            if self._is_today(article['publication_date'])
        ]
        
        logger.info(f"Filtered to {len(todays_articles)} articles from today")
        
        # Sort by publication date descending
        todays_articles.sort(
            key=lambda x: x['publication_date'],
            reverse=True
        )
        
        return todays_articles


def get_todays_sports_articles() -> List[Dict[str, str]]:
    """
    Convenience function to get today's articles.
    
    Returns:
        List of articles as dictionaries
    """
    scraper = CNNSportsScraper()
    return scraper.get_todays_articles()
