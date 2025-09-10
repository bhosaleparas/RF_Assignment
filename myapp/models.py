from django.db import models # type: ignore

class Student(models.Model):
    student_name = models.CharField(max_length=100)   
    CITY_CHOICES = [
        ("Pune", "Pune"),
        ("Mumbai", "Mumbai"),
        ("Delhi", "Delhi"),
        ("Bangalore", "Bangalore"),
    ]
    city = models.CharField(max_length=100, choices=CITY_CHOICES)  

    address = models.TextField()                     
    birth_date = models.DateField()                  
    is_active = models.BooleanField(default=True)     

    def __str__(self):
        return self.student_name
