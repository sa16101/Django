from django.shortcuts import render
from django.http import HttpResponse

def HomePage(request):
    return render(request, "index.html")

def aboutUs(request):
    return HttpResponse("Welcome to mysite")

def Course(request):
    return HttpResponse("Welcome to mysite course")

def courseDetails(request, courseid):
    return HttpResponse(f"Course ID: {courseid}")


    