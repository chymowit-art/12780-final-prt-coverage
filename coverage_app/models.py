from pathlib import Path
from django.db import models

class DataUpload(models.Model):
    title = models.CharField(max_length=100)

    excel_file = models.FileField(
        upload_to="route_data/"
    )

    geojson_file = models.FileField(
        upload_to='route_data/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.title}"

class AnalysisSubmission(models.Model):
    route_code = models.CharField(max_length=20)
    comments= models.TextField(blank=True)
    submitted_at=models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.route_code