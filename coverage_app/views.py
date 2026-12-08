import random, json
import geopandas as gpd
import pandas as pd

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import DataUpload, AnalysisSubmission
from .forms import DataUploadForm, AnalysisSubmissionForm
from .analysis import analyze_routes
from .maps import load_route_geojson

from django.http import HttpResponse, JsonResponse
from io import BytesIO

def dashboard(request):
   upload = DataUpload.objects.order_by(
      "-uploaded_at"
   ).first()

   if not upload:
      return render(
         request,
         "dashboard.html",
         {"upload": None}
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
'''
def hello(request):
   #return HttpResponse("Hello World from PIT Airport Train App!")

def facts_json(request):
   data = list(PITAirportTrainFact.objects.values())
   return JsonResponse(data, safe=False)



def random_fact_page(request):
   facts = PITAirportTrainFact.objects.all()
   if not facts.exists():
       return HttpResponse("No fun facts yet!", status=404)

   fact = random.choice(facts)
   return render(request, "random_fact_page.html", {"fact": fact})

def random_fact_json(request):
   facts = PITAirportTrainFact.objects.all()
   if not facts.exists():
       return JsonResponse({"error": "No fun facts found"}, status=404)
  
   fact = random.choice(facts)
   return JsonResponse({
       "id": fact.id,
       "fun_fact": fact.funFact,
       "date_added": fact.dateAdded,
   })

def facts_chart(request):
   rows = (
      PITAirportTrainFact.objects
      .values('dateAdded')
      .annotate(count=Count('id'))
      .order_by('dateAdded')
   )
   chart_data = {
      "labels" : [row["dateAdded"].isoformat() for row in rows],
      "counts": [row["count"] for row in rows],          
   }
   return render(request, "facts-chart.html", {"chart_data":chart_data})
'''