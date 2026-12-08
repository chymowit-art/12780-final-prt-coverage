import random, json
import geopandas as gpd
import pandas as pd

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import DataUpload, AnalysisSubmission
from .forms import DataUploadForm, AnalysisSubmissionForm
from .analysis import analyze_routes
from .maps import load_route_geojson

from django.http import HttpResponse, JsonResponse, Http404
from django.contrib import messages
from openpyxl import load_workbook
from io import BytesIO

def dashboard(request):
   upload = DataUpload.objects.order_by(
      "-uploaded_at"
   ).first()

   submissions = AnalysisSubmission.objects.order_by("-submitted_at").first()

   context = {
      "upload": upload,
      "submissions": submissions,
      "submission_form": AnalysisSubmissionForm(),
   }

   if not upload:
      return render(
         request,
         "dashboard.html",
         context
      )
   
   df = pd.read_excel(upload.excel_file.path)

   results = analyze_routes(df)

   
   route_geojson = load_route_geojson(
       upload.geojson_file.path
   )
   #route_map = create_route_map(
      #upload.geojson_file.path
   #)

   chart_labels = (
      results["route_summary"]["route_code"].tolist()

   )

   chart_scores = (
      results["route_summary"]["route_score"].fillna(0).tolist()

   )

   context = {
      "upload": upload,
      "results": results,
      #"route_map"
      #: route_map._repr_html_(),
      "route_geojson": route_geojson,
      "chart_labels": chart_labels,
      "chart_scores": chart_scores,
   }

   return render(
      request,
      "dashboard.html",
      context
   )

def upload_data(request):

    if request.method == "POST":

        form = DataUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "GIS data successfully uploaded!"
            )

            return redirect("dashboard")

    else:

        form = DataUploadForm()

    return render(
        request,
        "upload.html",
        {"form": form}
    )

def export_excel(request):
    upload = DataUpload.objects.latest("uploaded_at")
    df = pd.read_excel(upload.excel_file.path)
    output = BytesIO()

    df.to_excel(
        output,
        index=False,
        engine='openpyxl'
    )
    output.seek(0)
    response = HttpResponse(
        output.getvalue(),
        content_type=(
            "application.vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    response['Content-Disposition'] = (
        'attachment; filename="prt_route_analysis.xlsx"'
    )

    return response

def add_submission(request):
   if request.method == "POST":
      form = AnalysisSubmissionForm(request.POST)

      if form.is_valid():
         form.save()
         messages.success(request,"Analysis submission added successfully.")
         return redirect('dashboard')
   else:
      form = AnalysisSubmissionForm()

   return render(request, "submission_form.html", {
      "form":form,
      "heading": "Add Analysis Submission"
   })

def edit_submission(request, submission_id):
   submission = get_object_or_404(
      AnalysisSubmission,
      id=submission_id
   )

   if request.method == "POST":
      form = AnalysisSubmissionForm(
         request.POST,
         instance=submission
      )

      if form.is_valid():
         form.save()
         messages.success(request, "Submission updated successfully.")
         return redirect('dashboard')
      else:
         form = AnalysisSubmissionForm(instance=submission)

      return render(request, "submission_form.html", {
         "form":form,
         "heading": "Edit Analysis Submission"
      })

def delete_submission(request, submission_id):
   submission = get_object_or_404(
      AnalysisSubmission,
      id=submission_id
   )

   if request.method == "POST":
      submission.delete()
      messages.success(request, "Submission deleted successfully.")

   return redirect('dashboard')
      