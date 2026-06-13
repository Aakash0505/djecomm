from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
# Create your views here.

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user_obj = User.objects.filter(username=username)

        if user_obj.exists():
            messages.error(request, 'Error: User with this email or username already exists')
            return redirect('/register/') 
        
        user_obj = User.objects.create(first_name=first_name, last_name=last_name, email=email, username=username)
        user_obj.set_password(password)
        user_obj.save()
        messages.success(request, 'User created successfully')
        return redirect('/register/')

    return render(request, 'registration.html')


def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user_obj = User.objects.filter(username=username)
        if not user_obj.exists():
            messages.error(request, 'Error: User with this username does not exist')
            return redirect('/login/')
        
        user_obj = authenticate(username=username, password=password)

        if user_obj is None:
            messages.error(request, 'Error: Incorrect password')
            return redirect('/login/')

        login(request, user_obj)
        return redirect('/')

    return render(request, 'login.html') 


def logout_page(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('/login/')

