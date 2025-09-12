from django.urls import path
from . import views


urlpatterns = [
   path('', views.index, name='index'),
   path('list_students',views.list_students,name='list_students'),
   path('student_form',views.student_form,name='student_form'),
   path('edit_data/<int:id>',views.edit_data,name='edit_data'),
   path('delete/<int:id>/', views.delete_student, name='delete_student'),
]