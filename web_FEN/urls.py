from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("specialties/", views.specialties_list, name="specialties_list"),
    path("specialties/<int:pk>/", views.specialty_detail, name="specialty_detail"),
    path("departments/", views.departments_list, name="departments_list"),
    path("departments/<int:pk>/", views.department_detail, name="department_detail"),
]
