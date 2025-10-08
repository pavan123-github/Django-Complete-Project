from rest_framework import viewsets 
from .serializers import StudentSerializer
from .models import Student 

#model viewset

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    