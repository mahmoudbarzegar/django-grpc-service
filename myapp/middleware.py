from django.db import connection

from .db_logging import slow_query_logger


class SlowQueryLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        with connection.execute_wrapper(slow_query_logger):
            return self.get_response(request)
