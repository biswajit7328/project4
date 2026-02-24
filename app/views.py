from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def html(request):
    return HttpResponse('<h1>For frontend layer i learned HTML & CSS<h1/>')
    