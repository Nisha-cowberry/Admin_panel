from django.shortcuts import render,redirect,get_object_or_404
from accounts.models import User,Role
from django.contrib import messages
import datetime
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from dashboard.context_processors import user_role_department

@login_required(login_url="/accounts/login/")

def index(request):
    context = {'username': request.user.username}
    context.update(user_role_department(request))
    return render(request,"dashboard/index.html",context)

def user_list(request):
    users = User.objects.all()
    return render(request, "dashboard/userlist.html", {'users': users})
    
def employee(request):
    return render(request,"dashboard/employee.html")

def leave_application(request):
    return render(request,"dashboard/leave_application.html")

# ................ User Create ..........................

# def user_create(request, user_id=None):
#     user = None
#     if user_id:  # If ID is passed, we're editing
#         user = get_object_or_404(User, pk=user_id)
    
#     if request.method == "POST":
        
       
#         # If editing, update existing user; otherwise create new
#         if user:
#             user.first_name = request.POST.get("first_name")
#             user.last_name = request.POST.get("last_name")
#             user.username = request.POST.get("username")
#             user.email = request.POST.get("email")
#             user.mobile = request.POST.get("mobile")
#             user.dob = request.POST.get("dob")
#             user.role = request.POST.get("role")
#             user.department = request.POST.get('department')
#             user.save()
#             return redirect('/userslist')
#             messages.success(request, "User updated successfully.")

#         else:
#             # Creating new user
#             first_name = request.POST.get("first_name")
#             last_name = request.POST.get("last_name")
#             username = request.POST.get("username")
#             email = request.POST.get("email")
#             password = request.POST.get("password")
#             mobile = request.POST.get("mobile")
#             dob = request.POST.get("dob")
#             role = request.POST.get("role")
#             department = request.POST.get("department")

#             User.objects.create_user(
#                 first_name= first_name,
#                 last_name=last_name,
#                 username=username,
#                 email=email,
#                 password=password,
#                 mobile=mobile,
#                 dob=dob,
#                 role=role,
#                 department=department,
#             )
#             messages.success(request, "User created successfully.")

#         return redirect('/usercreate')

#     return render(request, "dashboard/usercreate.html", {'user': user})



def user_create(request, user_id=None):
    user = None
    if user_id:
        user = get_object_or_404(User, pk=user_id)

    roles = Role.objects.all()  

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        mobile = request.POST.get("mobile")
        dob = request.POST.get("dob")
        department = request.POST.get("department")
        selected_roles = request.POST.getlist("roles")  # get multiple roles 

        if user:  
            # Editing user
            user.first_name = first_name
            user.last_name = last_name
            user.username = username
            user.email = email
            user.mobile = mobile
            user.dob = dob
            user.department = department
            user.save()
            
            user.roles.set(selected_roles)  # assign multiple roles
            # messages.success(request, "User updated successfully.")
            return redirect('userlist')

        else:  
            # Creating user
            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password,
                mobile=mobile,
                dob=dob,
                department=department,
            )
            user.roles.set(selected_roles)
            messages.success(request, "User created successfully.")
            return redirect('usercreate')

    return render(request, "dashboard/usercreate.html", {'user': user,'roles': roles,})


# ............. Delete User ...............

def delete_user(request,user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('userlist')

# ............... Update User..............

def edit_user(request, userid):
    user = get_object_or_404(User, id=userid)
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.mobile = request.POST.get('mobile')
        user.dob = request.POST.get('dob')
        user.role = request.POST.get('role')
        user.department = request.POST.get('department')

        user.save()
        return redirect('userlist')
    return render(request, 'dashboard/usercreate.html', {'user': user})



