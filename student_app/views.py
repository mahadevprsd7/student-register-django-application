from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_app/list.html', {'students': students})

@login_required(login_url='/login/')
def add_student(request):
    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')
        
    return render(request, 'student_app/add.html', {'form': form})

@login_required(login_url='/login/')
def update_student(request, id):
    std = Student.objects.get(id=id)
    form = StudentForm(instance=std)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=std)
        form.save()
        return redirect('student_list')
    
    return render(request, 'student_app/update.html', {'form': form})

@login_required(login_url='/login/')
def delete_student(request, id):
    std = Student.objects.get(id=id)
    std.delete()
    return redirect('student_list')

def student_register(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']

        User.objects.create_user(
            username=username,
            password=password
        )
        return redirect('student_login')
    return render(request, 'register.html')

def student_login(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request, user)
            return redirect('student_list')
        else:
            return render(request, 'login.html', {'error':'Invalid User Credentials'})
        
    return render(request, 'login.html')

def student_logout(request):
    logout(request)
    return redirect('/login/')