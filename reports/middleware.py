
import logging
import time

logger = logging.getLogger('application')


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.perf_counter()

        response = self.get_response(request)

        duration = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        log_data = {
            'http_method': request.method,
            'path': request.path,
            'status_code': response.status_code,
            'duration_ms': duration,
        }

        if response.status_code >= 500:
            logger.error('request_failed', extra=log_data)

        elif response.status_code >= 400:
            logger.warning('request_warning', extra=log_data)

        else:
            logger.info('request_completed', extra=log_data)

        return response
