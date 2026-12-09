from django.urls import path
from . import views

urlpatterns = [
   path("", views.dashboard, name="dashboard"),
   path("upload/", views.upload_data, name="upload_data"),
   path("export/", views.export_excel, name='export_excel'),
   path("submissions/",views.manage_submissions,name="manage_submissions"),
   
]



