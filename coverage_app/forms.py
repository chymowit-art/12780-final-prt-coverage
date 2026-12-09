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

class RouteRecordForm(forms.Form):

    route_code = forms.CharField(max_length=20)
    route_name = forms.CharField(max_length=100)
    direction = forms.CharField(max_length=30)
    Miles = forms.FloatField(min_value=0)
    Join_Count = forms.IntegerField(min_value=0,required=False)
    RouteScore = forms.FloatField(required=False)