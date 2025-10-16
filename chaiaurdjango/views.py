# You only need HttpResponse for this method
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
    # Returns a simple text response for the home page
    #return HttpResponse("<h1>Welcome to the Home Page!</h1><p>This is sent directly from the view.</p>")
    return render(request, 'websites/index.html')
    

def about(request):
    # Returns a simple text response for the about page
    return HttpResponse("This is the About Page.")

def contact(request):
    # Returns a simple text response for the contact page
    return HttpResponse("Contact us here.")