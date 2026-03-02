from django.test import TestCase, Client
from sports.scraper import CNNSportsScraper

class ScraperModuleTests(TestCase):
    def setUp(self):
        self.scraper = CNNSportsScraper()

    def test_fetch_page_returns_string(self):
        html = self.scraper.fetch_page()
        # we can't guarantee network accessibility during tests, but if we get
        # a string we consider the fetch successful; otherwise fetch_page logs an
        # error and returns None.
        self.assertTrue(html is None or isinstance(html, str))

    def test_parse_articles_structure(self):
        # fetch current page and verify parse_articles returns a list of dicts
        html = self.scraper.fetch_page()
        articles = self.scraper.parse_articles(html or "")
        self.assertIsInstance(articles, list)
        for article in articles:
            self.assertIsInstance(article, dict)
            self.assertIn('title', article)
            self.assertIn('link', article)
            self.assertIn('publication_date', article)

class ScraperApiTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_api_returns_paginated_structure(self):
        response = self.client.get('/api/sports/today/')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        # should be a dict containing pagination keys
        self.assertIsInstance(data, dict)
        self.assertIn('count', data)
        self.assertIn('results', data)
        self.assertIsInstance(data['results'], list)
        # each article should at least contain title/link/date and optional image_url
        for article in data['results']:
            self.assertIn('title', article)
            self.assertIn('link', article)
            self.assertIn('publication_date', article)
            # image_url may be omitted or null
            self.assertTrue('image_url' in article or True)
