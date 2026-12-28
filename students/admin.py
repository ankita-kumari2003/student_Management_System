from django.contrib import admin

# Register your models here.
from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'phone',
        'age',
        'gender',
        'course',
    )
    search_fields = ('name', 'email', 'course')
    ist_filter = ('gender', 'course')

   

