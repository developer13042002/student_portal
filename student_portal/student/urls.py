from django.urls import path
from . import views

urlpatterns = [
    path('new/', views.student_create, name='student_create'),
    path('list/', views.student_list, name='student_list'),
]