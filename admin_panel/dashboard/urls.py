from django.urls import path
# from . import views
from .views import user_create,index,user_list

urlpatterns =[
    path('usercreate/',user_create, name='usercreate'),
    path('index/',index, name='index'),
    path('userlist/', user_list, name = 'userlist'),

]