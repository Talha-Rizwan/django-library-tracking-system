from rest_framework.pagination import PageNumberPagination

class CustomPagePagination(PageNumberPagination):
    """Custom pagination class"""

    page_size = 10  # default size
    page_size_query_param = 'page_size'
    max_page_size = 100
