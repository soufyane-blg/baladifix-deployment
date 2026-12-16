from rest_framework.test import APITestCase
from rest_framework import status
from .models import Report


class ReportTests(APITestCase):

    def test_create_report(self):
        data = {
            "title": "Broken Street Light",
            "description": "Street light is not working",
            "category": "streetlight",
            "location": "Istanbul"
        }

        response = self.client.post(
            "/api/reports/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Report.objects.count(), 1)
        self.assertEqual(
            Report.objects.first().title,
            "Broken Street Light"
        )


    def test_list_reports(self):
        Report.objects.create(
            title="Broken Road",
            description="There is a hole in the road",
            category="road",
            location="Istanbul"
        )

        response = self.client.get("/api/reports/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]["title"],
            "Broken Road"
        )


    def test_retrieve_report(self):
        report = Report.objects.create(
            title="Broken Street Light",
            description="Street light is not working",
            category="streetlight",
            location="Istanbul"
        )

        response = self.client.get(
            f"/api/reports/{report.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(
            response.data["title"],
            "Broken Street Light"
        )
        self.assertEqual(
            response.data["id"],
            report.id
        )



    def test_retrieve_nonexistent_report(self):
        response = self.client.get("/api/reports/9999/")

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )


    def test_create_report_invalid_category(self):
        data = {
            "title": "Test Report",
            "description": "Testing invalid category",
            "category": "invalid_category",
            "location": "Istanbul"
        }

        response = self.client.post(
            "/api/reports/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
