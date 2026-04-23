from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("Hello, welcome to my personal website!")
def about(request):
    context = {"name": "Alice"}  # new
    return render(request, 'pages/about.html', context)
# Create your views here.
