from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student 

# Create your views here.
def home(request):
    mem = Student.objects.all()
    return render(request,"home.html", {'mem':mem})

def create_view (request):
    return render(request,"create.html")

def create_student(request):
    if request.method =="POST":
        s_id = request.POST.get ("s_id")
        s_name = request.POST.get ("s_name")
        s_dept = request.POST.get ("s_dept")

        if s_id and s_name and s_dept:
            Student.objects.create(s_id=s_id, s_name=s_name, s_dept=s_dept)
            return redirect ("/")
        return render (request, "create.html")

def delete_student(request, student_id):
    student = Student.objects.get(id=student_id)
    student.delete()
    return redirect("/")

def edit_view(request, student_id):
    student = Student.objects.get(id=student_id)
    return render(request, "edit.html", {'student': student})

def edit_student(request, student_id):
    if request.method == "POST":
        student = Student.objects.get(id=student_id)
        student.s_id = request.POST.get("s_id")
        student.s_name = request.POST.get("s_name")
        student.s_dept = request.POST.get("s_dept")
        student.save()
        return redirect("/")
    return redirect("/")