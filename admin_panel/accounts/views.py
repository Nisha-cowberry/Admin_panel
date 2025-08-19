from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import User

from django.urls import reverse


def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        dob = request.POST.get("dob")
        role = request.POST.get("role")
        department = request.POST.get("department")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            print("email exsist")
            return redirect("/register")

        user = User(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            mobile=mobile,
            dob=dob,
            role=role,
            department=department,
            password=password
        )
        user.set_password(password)  
        user.save()
        print("user saved")
        messages.success(request, "Registration successful.")
        return redirect("/login")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, email=email, password=password)
        
        if user is not None:  
            login(request, user)
            return redirect(reverse("index"))
        else:
            print("invlaid email or password")
            messages.error(request, "Invalid email or password.")
            
    
    return render(request, "accounts/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")

# #login_required
# def dashboard_view(request):

#     users= User.objects.all()  

#     return render(request, "accounts/dashboard.html",{'users':users})




