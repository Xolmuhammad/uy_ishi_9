from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest
from .models import Car, Category
from .forms import CarForm


def index(request: HttpRequest):
    cars = Car.objects.all()
    categories = Category.objects.all()
    context = {
        "title": "Avtosalon - Asosiy sahifa",
        "cars": cars,
        "categories": categories
    }
    return render(request, "app/index.html", context)


def car_by_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    cars = Car.objects.filter(category=category)
    categories = Category.objects.all()
    context = {
        "title": category.name,
        "cars": cars,
        "categories": categories
    }
    return render(request, "app/index.html", context)


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    context = {
        "car": car
    }
    return render(request, "app/detail.html", context)


def create_car(request: HttpRequest):
    if request.method == 'POST':
        form = CarForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            car = form.save()
            return redirect('car_detail', pk=car.id)

    context = {
        "form": CarForm(),
        "title": "Yangi mashina qo'shish"
    }
    return render(request, "app/car_form.html", context)



def update_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = CarForm(data=request.POST, files=request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect('car_detail', pk=car.id)

    form = CarForm(instance=car)
    context = {
        "form": form,
        "title": "Tahrirlash"
    }
    return render(request, "app/car_form.html", context)


def delete_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == "POST":
        car.delete()
        return redirect('home')

    context = {
        "car": car
    }
    return render(request, "app/confirm_delete.html", context)