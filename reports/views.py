from django.http import JsonResponse
from rest_framework import generics

from .models import Report
from .serializers import ReportSerializer
import logging

logger = logging.getLogger('application')



class ReportListCreateView(generics.ListCreateAPIView):

    queryset = Report.objects.all().order_by('-created_at')
    serializer_class = ReportSerializer

    def perform_create(self, serializer):
        report = serializer.save()

        logger.info(
            'report_created',
            extra={
                'report_id': report.id,
                'category': report.category,
            }
        )



class ReportDetailView(generics.RetrieveAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer


def health_check(request):
    return JsonResponse({
        "status": "healthy",
        "application": "BaladiFix API"
    })

