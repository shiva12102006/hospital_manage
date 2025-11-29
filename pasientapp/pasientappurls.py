
from django.urls import path
from . import views


urlpatterns = [

    path('pasientdash/', views.pasientdash, name='pasientdash'),


    
]