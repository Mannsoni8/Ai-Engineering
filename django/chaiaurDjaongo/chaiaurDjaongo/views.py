from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello world you are at home page")

def about(request):
    return HttpResponse("Hello world you are at about page")

def contact(request):
    return HttpResponse("Hello world you are at contact page")
