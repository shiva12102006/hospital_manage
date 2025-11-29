from django.shortcuts import render,redirect
from . models import *

from django.contrib import messages


# Create your views here.
def index(request):
     return render(request, 'index.html')
def base(request):
     return render(request,'base.html')
def contact(request):
    
       

      return render(request, 'contact.html')


def login(request):
    
     return render(request,'login.html')

def reg(request):
    
     return render(request,'register.html')
  

