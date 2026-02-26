from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('category/<int:category_id>/', views.car_by_category, name='car_by_category'),
    path('car/<int:pk>/', views.car_detail, name='car_detail'),
    path('car/add/', views.create_car, name='create_car'),
    path('car/<int:pk>/edit/', views.update_car, name='update_car'),
    path('car/<int:pk>/delete/', views.delete_car, name='delete_car'),
]