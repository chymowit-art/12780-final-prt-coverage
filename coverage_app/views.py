from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse, JsonResponse
from .models import BusRoutes

import random
from django.http import HttpResponse, JsonResponse
from .models import PITAirportTrainFact
from django.shortcuts import get_object_or_404, render
from django.db.models import Count

def hello(request):
   return HttpResponse("Hello World from PIT Airport Train App!")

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