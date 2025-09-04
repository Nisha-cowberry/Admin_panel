from django.urls import path
# from . import views
from .views import user_create,index,user_list,employee,delete_user,leave_application

urlpatterns =[
   
    path('index/',index, name='index'),
    path('employee/',employee, name='employee'),
    path('leave/', leave_application, name ='leave'),
    path('userslist/', user_list, name = 'userlist'),
     path('usercreate/',user_create, name='usercreate'),
    path('usercreate/<int:user_id>/',user_create,name='edit_user'),
    path('deleteuser/<int:user_id>/', delete_user, name='delete_user'),
]