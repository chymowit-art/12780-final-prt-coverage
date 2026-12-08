from django import forms
from .models import DataUpload, AnalysisSubmission

class DataUploadForm(forms.ModelForm):

    class Meta:

        model = DataUpload

        fields = [
            "title",
            "excel_file",
            "geojson_file"
        ]

class AnalysisSubmissionForm(forms.ModelForm):

    class Meta:
        model = AnalysisSubmission

        fields = [
            "route_code",
            "comments"
        ]

        widgets = {
            "route_code": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "Enter PRT route code"
            }),
            "comments": forms.Textarea(attrs={
                "class": "form-input",
                "placeholder": "Enter analysis comments...",
                "rows": 3
            })
        }

