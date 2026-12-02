from django.shortcuts import render
from .models import FoodItem, Administration, Contact

def home(request):
    return render(request, 'index.html')


def menu(request):
    foods = FoodItem.objects.all()
    return render(request, 'menu.html', {'foods': foods})


def administration(request):
    members = Administration.objects.all()
    return render(request, 'administration.html', {'members': members})


def contact(request):
    contact_details = Contact.objects.first()
    return render(request, 'contact.html', {'contact': contact_details})