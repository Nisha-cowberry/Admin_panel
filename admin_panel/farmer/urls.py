from django.urls import path
from .views import farmer_data, farmer_details


urlpatterns =[
    path('farmerdata/',farmer_data, name='farmerdata'),
    path('farmerdetails/', farmer_details , name = 'farmerdetails'),
    
]