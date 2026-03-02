"""
Views for the sports app.

Provides REST endpoints for fetching sports articles.
"""

import logging
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .scraper import get_todays_sports_articles
from .serializers import SportsArticleSerializer

logger = logging.getLogger(__name__)


@api_view(['GET'])
def today_articles(request):
    """
    GET /api/sports/today/
    
    Fetch today's sports articles from CNN Sports.
    
    Returns:
        200: List of articles with title, link, publication_date
        500: Error message if scraping fails
    """
    try:
        logger.info("Fetching today's sports articles")
        
        # Get articles from scraper
        articles = get_todays_sports_articles()
        
        # paginate using DRF's PageNumberPagination; page/page_size from query params
        from rest_framework.pagination import PageNumberPagination
        paginator = PageNumberPagination()
        # allow clients to override page size via query param (defaults to 20)
        paginator.page_size = request.GET.get('page_size', 20)
        result_page = paginator.paginate_queryset(articles, request)

        serializer = SportsArticleSerializer(result_page, many=True)
        
        logger.info(f"Successfully retrieved {len(articles)} articles (page size {paginator.page_size})")
        return paginator.get_paginated_response(serializer.data)
        
    except Exception as e:
        logger.error(f"Error fetching articles: {str(e)}", exc_info=True)
        return Response(
            {
                'error': 'Failed to fetch articles',
                'detail': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
