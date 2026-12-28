from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from .models import Student
from .forms import StudentForm

# Dashboard
def dashboard(request):

    total_students = Student.objects.count()

    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'recent_students': recent_students,
    }

    return render(request, 'dashboard.html', context)


# Add Student
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'student_form.html', {
        'form': form,
        'title': 'Add Student'
    })


# Student List and Search
def student_list(request):

    query = request.GET.get('q', '')

    students = Student.objects.all().order_by('-id')

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(course__icontains=query)
        )

    return render(request, 'student_list.html', {
        'students': students,
        'query': query,
    })


# Update Student
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'student_form.html', {
        'form': form,
        'title': 'Update Student'
    })


# Delete Student
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')

    return redirect('student_list')


# Bulk Add Students

from django.forms import modelformset_factory

def bulk_add_students(request):

    StudentFormSet = modelformset_factory(
        Student,
        form=StudentForm,
        extra=5
    )

    if request.method == 'POST':
        formset = StudentFormSet(
            request.POST,
            queryset=Student.objects.none()
        )

        if formset.is_valid():
            formset.save()
            return redirect('student_list')

    else:
        formset = StudentFormSet(
            queryset=Student.objects.none()
        )

    return render(
        request,
        'bulk_add.html',
        {'formset': formset}
    )