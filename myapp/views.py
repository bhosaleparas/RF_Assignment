from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Student

def index(request):
    city=Student.CITY_CHOICES
    return render(request,"index.html",{'city':city})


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
        print(request.POST)

        print(is_active)
        return redirect("test")  

    return render(request, "test1.html")

def test(request):
    return render(request,'test2.html')


def list_students(reqest):
    return render(reqest,'test1.html')


def cancel_form(request):
    return render(request,'test1.html')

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