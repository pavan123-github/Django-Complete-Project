from django.shortcuts import render,redirect
from .models import Student,Teacher 
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login,authenticate,logout

#for class based view
from django.views import View

# for simpleviewset
from django.shortcuts import get_object_or_404
from .serializers import TeacherSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status






def index(request):
    students = Student.objects.all()
    return render(request,"index.html", {'students':students})


def signup(request):
    if request.method=='POST':
        username = request.POST['username']
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        password = request.POST['password']
        rpassword = request.POST['rpassword']
        if User.objects.filter(username=username).exists():
            messages.error(request,'username already exists')
            return redirect('/signup')
        elif User.objects.filter(email=email).exists():
            messages.error(request,'email already exists')
            return redirect('/signup')
        elif password!=rpassword:
            messages.error(request,'password did not match with confirm password')
            return redirect('/signup')
        else:
            user = User.objects.create_user(username=username,email=email,first_name=fname,last_name=lname,password=password)
            user.save()
            messages.success(request,'user created successfully!')
            return redirect('/login')
    else:
        return render(request,'signup.html')

def user_login(request):
    if request.method=='POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # breakpoint()
            login(request,user)
            messages.success(request,'user login successfully!')
            return redirect('/')
        else:
            return render(request, 'login.html')
    else:
        return render(request, 'login.html')



def user_logout(request):
    logout(request)
    messages.success(request,'user logged out successfully!')
    return redirect('/')

# simple viewset or customeviewset
class TeacherViewset(viewsets.ViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    
    def list(self,request):
        queryset = Teacher.objects.all()
        serializer = TeacherSerializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        queryset = Teacher.objects.all()
        teacher = get_object_or_404(queryset, pk=pk)
        serializer = TeacherSerializer(teacher)
        return Response(serializer.data)
    
    
    def create(self, request, pk=None):
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'status': 'Teacher created successfully!'}, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TeachersView(View):
    def get(self,request):
        teachers = Teacher.objects.all() 
        return render(request, 'teachers.html', {'teachers': teachers})


#for model form 
from .form import TeacherForm
def home_view(request):
    form = TeacherForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
    return render(request, "teacherform.html", {'form':form})