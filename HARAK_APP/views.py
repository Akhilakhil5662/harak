from django.shortcuts import render
from .forms import Signform
from .models import Sign


# Create your views here.

def cart(request):
    return render (request,'cart.html')

def checkout(request):
    return render (request,'checkout.html')

def contact(request):
    return render (request,'contact.html')

def index(request):
    return render (request,'index.html')

def shop(request):
    return render (request,'shop.html')

def login(request):
    return render (request,'login.html')

def signup(request):
    if request.method == "POST":
        user=Signform(request.POST)
        if user.is_valid():
            user.save()
            print("data saved")
        else:
            print("error occured")
        return render (request,'signup.html',{"forms":user})
            
   
    return render (request,'signup.html')

def about(request):
    return render (request,'about.html')

def help(request):
    return render (request,'help.html')

def product_add(request):
    return render (request,'product_add.html')