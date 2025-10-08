from rest_framework import serializers 
from .models import Student,Teacher

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        # fields = ['url', 'username', 'email', 'is_staff']
        fields = '__all__'
        # fields = ['name']
        
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"
        
    