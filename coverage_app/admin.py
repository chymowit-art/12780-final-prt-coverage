from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import DataUpload, AnalysisSubmission

admin.site.register(DataUpload)
admin.site.register(AnalysisSubmission)
