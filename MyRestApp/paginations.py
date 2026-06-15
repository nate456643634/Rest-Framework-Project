from rest_framework.pagination import PageNumberPagination

class TaskPagination(PageNumberPagination):
    page_size = 5
    page_size_query_params = 'page_size'
    max_size_page = 20
    page_query_params = 'page_size_query_params'
