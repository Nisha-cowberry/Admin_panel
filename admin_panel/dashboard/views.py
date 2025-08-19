from django.shortcuts import render
from accounts.models import User

# Create your views here.
# def user_create(request):

#     return render(request,"dashboard/usercreate.html")

def index(request):
    return render(request,"dashboard/index.html")

def user_list(request):
    users = User.objects.all()
    return render(request, "dashboard/userlist.html", {'users': users})

def user_create(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name"),
        last_name = request.POST.get("last_name"),
        username = request.POST.get("username")
        email = request.POST.get("email"),
        password = request.POST.get("password"),
        role =  request.POST.get("role"),
        department =  request.POST.get("department"),
        mobile =  request.POST.get("mobile"),
        dob =  request.POST.get("dob"),

        user = User(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            mobile=mobile,
            dob=dob,
            role=role,
            department=department,
            password=password,
        )

        user.set_password(password)  
        user.save()
        print("user saved")
        messages.success(request, "User Created.")
        # return redirect("/usercreate")

    return render(request, "dashboard/usercreate.html")





# def dashboard_view(request):

#    users= User.objects.all()  

#  return render(request, "dashboard/das.html",{'users':users})