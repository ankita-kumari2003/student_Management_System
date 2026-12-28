from django.db import models

# Create student models.

class Student(models.Model):
    GENDER_CHOICES=[
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other'),
    ]
    name= models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    phone= models.CharField(max_length=15)
    age=models.PositiveIntegerField()
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES)
    course=models.CharField(max_length=100)
    address=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
