from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *


# Create your views here.

def index(request):
    return render(request, 'index.html')
# def register(request):
#     return render(request, 'register.html')
# def login(request):
#     return render(request, 'login.html')


# def create_user(request):
#     if request.method == "GET":
#         return render(request, 'register.html')
#     else:
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST['password']
#         User.objects.create_user(username=username, email=email, password=password)
#         return render(request, 'index.html')




def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.info(request, "Username already exists")
            return redirect('register')
        elif User.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
            return redirect('register')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Registration successful!")
            return redirect('/')
    else:
        # Render registration form on GET request
        return render(request, 'register.html')


def logu(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user=auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, "invalid login")
            return redirect('logu')
    return render(request, 'login.html')

def product(request):
   product = Product.objects.filter(status=0)
   return render(request, 'product.html', {'product':product})

def category(request):
    category = Category.objects.filter(status=0)
    return render(request, 'collection.html', {'category':category})