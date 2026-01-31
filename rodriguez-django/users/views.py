from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def users(request):
    return HttpResponse('Here are the Lists of Users')

def profile (request):
    return render(request,'profile.html')

def register(request):
    return render(request,'register.html')


