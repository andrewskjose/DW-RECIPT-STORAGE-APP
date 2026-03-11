from django.urls import path
from Basics import views
urlpatterns = [

path('Sum/',views.Sum,name="Sum"),
 path('largest/',views.largest,name="largest"),
  path('calculators/',views.calculators,name="calculators"),
]
