from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    def __str__(self):
        return self.name 


class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField() 
    branch = models.CharField(max_length=20)
    address = models.CharField(max_length=30)
    teacher = models.ForeignKey(
        Teacher, 
        on_delete=models.CASCADE, 
        related_name='students',
    )
    def __str__(self):
        return self.name    
    
