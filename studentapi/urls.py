from django.urls import path,include
from . import views


urlpatterns = [
    path('students/register/', views.register_student, name='register_student'),
    path('students/list/', views.list_students, name='list_students'),
 
]
