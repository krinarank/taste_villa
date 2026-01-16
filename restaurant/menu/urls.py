from django.urls import path
from . import views

urlpatterns = [
   path('panel/menu/', views.admin_food_list, name='admin_food_list'),
   path('panel/menu/add/', views.admin_food_add, name='admin_food_add'),
   path('panel/menu/delete/<int:id>/', views.admin_food_delete, name='admin_food_delete'),
]
