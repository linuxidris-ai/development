from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.home, name='home'),
    path('items/', views.inventory_list, name='inventory_list'),
    path('departments/', views.department_list, name='department_list'),
    path('add/', views.add_item, name='add_item'),
    path('delete/<int:item_id>/', views.delete_item, name='delete_item'),
    path('low-stock/', views.low_stock_items, name='low_stock'),
]