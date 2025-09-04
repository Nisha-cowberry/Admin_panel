from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.add_items, name='add-items'),
    path('get/',views.get_items, name='get-items'),
    path('get/<int:pk>/',views.get_items_id, name='get-items_id'),

]