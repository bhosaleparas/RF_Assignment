from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib import messages
from .models import Student

def index(request):
    city=Student.CITY_CHOICES
    return render(request,"index.html",{'cities':city})


def student_form(request):
    if request.method == "POST":
        student_name = request.POST.get("name")
        city = request.POST.get("city")
        address = request.POST.get("address")
        birth_date = request.POST.get("dob")
        is_active = request.POST.get("is_active") == "on"  
    
       
        Student.objects.create(
            student_name=student_name,
            city=city,
            address=address,
            birth_date=birth_date,
            is_active=is_active
        )
        messages.success(request, "Data Saved Successfully.")
        return redirect("list_students")  

    return render(request, "index.html")


def edit_data(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.student_name = request.POST['name']
        student.city = request.POST['city']
        student.birth_date = request.POST['dob']
        student.address = request.POST['address']
        student.is_active = True if 'is_active' in request.POST else False
        student.save()
        messages.warning(request, "Data edited Successfully.")
        return redirect('list_students')

    return render(request, 'index.html', {
        'student': student,
        'cities': Student.CITY_CHOICES  
    })


def list_students(reqest):
    students = Student.objects.all()
    city=Student.CITY_CHOICES
    return render(reqest,'list.html',{'students':students,'cities':city})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.error(request, "Data deleted Successfully.")
    return redirect('list_students')  



def my_api(request):
    if request.method == "GET":
        return JsonResponse({"message": "This is a GET request"})

    elif request.method == "POST":
        data = json.loads(request.body)
        return JsonResponse({"message": "Data received", "data": data})

    elif request.method == "PUT":
        data = json.loads(request.body)
        return JsonResponse({"message": "Data updated", "data": data})

    elif request.method == "DELETE":
        return JsonResponse({"message": "Resource deleted"})

    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)