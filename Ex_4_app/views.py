from django.shortcuts import render
from .models import Book

def home(request):
    return render(request, 'home.html')

def about(request):
    books = Book.objects.all()
    context = {"books": books}
    return render(request, "about.html", context)