from django.urls import path
from .views import farmer_data


urlpatterns =[
    path('farmerdata/',farmer_data, name='farmerdata')
]