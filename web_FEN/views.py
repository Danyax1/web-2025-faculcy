from django.shortcuts import render, get_object_or_404
from .models import HomePage, Specialty, Department

def home(request):
    homepage = HomePage.objects.first()
    return render(request, "home.html", {"homepage": homepage})

def specialties_list(request):
    specialties = Specialty.objects.all()
    return render(request, "specialties_list.html", {"specialties": specialties})

def specialty_detail(request, pk):
    specialty = Specialty.objects.get(pk=pk)
    return render(request, "specialty_detail.html", {"specialty": specialty})

def departments_list(request):
    departments = Department.objects.all()
    return render(request, "departments_list.html", {"departments": departments})

def department_detail(request, pk):
    department = Department.objects.get(pk=pk)
    return render(request, "department_detail.html", {"department": department})
