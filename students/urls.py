from django.urls import path
from . import views

urlpatterns = [

    path('', views.dashboard, name='dashboard'),

    path('add/', views.add_student, name='add_student'),

    path('list/', views.student_list, name='student_list'),

    path('update/<int:id>/', views.update_student, name='update_student'),

    path('delete/<int:id>/', views.delete_student, name='delete_student'),

    path('bulk_add/', views.bulk_add_students, name='bulk_add_students'),

]