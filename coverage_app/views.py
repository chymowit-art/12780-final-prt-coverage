import json
import pandas as pd
import uuid
import json

from django.shortcuts import render, redirect
from django.contrib import messages

from .models import DataUpload, AnalysisSubmission
from .forms import DataUploadForm, AnalysisSubmissionForm
from .analysis import analyze_routes
from .maps import load_route_geojson

from django.http import HttpResponse
from django.contrib import messages
from openpyxl import load_workbook
from django.views.decorators.http import require_POST
from io import BytesIO

DISPLAY_COLUMNS = [
    "Join_Count",
    "route_code",
    "route_name",
    "direction",
    "Miles",
    "RouteScore",
]

NUMERIC_FIELDS = [
    "Join_Count",
    "Miles",
    "RouteScore",
]

def dashboard(request):
   upload = DataUpload.objects.order_by(
      "-uploaded_at"
   ).first()

   context = {
      "upload": upload,
      "excel_records": [],
      "route_numbers": [],
      "results": None,
      "route_geojson": None,
      "chart_labels": [],
      "chart_scores": [],
    }
   
   if not upload:
      return render(
         request,
         "dashboard.html",
         context
      )

   df = pd.read_excel(upload.excel_file.path)

   route_numbers = (
       df["route_code"]
       .dropna()
       .astype(str)
       .str.strip()
       .drop_duplicates()
       .sort_values()
       .tolist()
   )



   if "route_id" not in df.columns:
       df.insert(0, "route_id",range(1, len(df)+1))
       df.to_excel(upload.excel_file.path, index=False)

   results = analyze_routes(df)

   

   excel_records = json.loads(
         df.astype(object)
         .where(pd.notna(df),None)
         .to_json(orient='records')
   )

   
   


   
   

   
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
   context.update({
      "results": results,
      "route_numbers": route_numbers,
      "excel_records": excel_records,
      "route_geojson": route_geojson,
      "chart_labels": chart_labels,
      "chart_scores": chart_scores,
   })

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



@require_POST
def manage_submissions(request):
   
   upload = DataUpload.objects.order_by("-uploaded_at").first()

   if not upload:
      messages.error(request, "Please upload excel dataset first")
      return redirect('dashboard')

   file_path = upload.excel_file.path

   df = pd.read_excel(upload.excel_file.path)

   if "route_id" not in df.columns:
      df.insert(
         0,
         "route_id",
         [uuid.uuid4().hex for _ in range(len(df))]
        )
      df.to_excel(file_path,index=False)

   df['recrod_id'] = df['route_id'].astype(str)

   action = request.POST.get('action')

   if action =='add':
      new_id = (
         int(pd.to_numeric(df["route_id"], errors="coerce").max()) + 1
         if not df.empty and "route_id" in df.columns
         else 1
      )

      new_record = {column: pd.NA for column in df.columns}
      new_record["route_id"] = new_id

      for field in DISPLAY_COLUMNS:
         value = request.POST.get(field, "").strip()

         if field in NUMERIC_FIELDS:
               new_record[field] = (
                  float(value) if value else pd.NA
               )
         else:
               new_record[field] = value

      df = pd.concat(
         [df, pd.DataFrame([new_record])],
         ignore_index=True
      )
      messages.success(request, "Excel record added successfully!")

   
   elif action == "delete":

      route_code = request.POST.get("route_code", "").strip()

      if not route_code:
         messages.error(
               request,
               "Please select a route number."
         )
         return redirect("dashboard")

      # Match the route number as text
      matching_routes = (
         df["route_code"]
         .astype("string")
         .str.strip()
         == route_code
      )

      deleted_count = int(matching_routes.sum())

      df = df.loc[~matching_routes].copy()

      if deleted_count > 0:
         messages.success(
               request,
               f"Deleted route {route_code}: "
               f"{deleted_count} record(s) removed."
         )
      else:
         messages.warning(
               request,
               f"No records found for route {route_code}."
         )

   else:
      messages.error(request, "Invalid action.")
      return redirect("dashboard")

   # Save updated Excel spreadsheet
   df.to_excel(file_path, index=False, engine="openpyxl")

   return redirect("dashboard")

'''     
      form = AnalysisSubmissionForm(request.POST)

      if form.is_valid():
         form.save()
         messages.success(request,"Route submission added successfully.")
         return redirect('dashboard')

   elif request.method == 'POST' and request.POST.get('action') == 'edit':
      submission_id = request.POST.get('submission_id')
      submission = get_object_or_404(
         AnalysisSubmission,
         id=submission_id
      )

      form = AnalysisSubmissionForm(
         request.POST,
         instance=submission
      )

      if form.is_valid():
         form.save()
         messages.success(request, "Route submission updated")
         return redirect('dashboard')

   elif request.method == 'POST' and request.POST.get('action')=='delete':
      submission_id = request.POST.get('submission_id')
      submission = get_object_or_404(
         AnalysisSubmission,
         id = submission_id
      )
      submission.delete()

      messages.success(request, "Route submission deleted")
      return redirect('dashboard')

   return redirect('dashboard')
'''
