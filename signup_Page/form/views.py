from django.shortcuts import render, redirect
from .models import Users
from django.db.models import Q

def login(request):
    return render(request, 'login.html')

def signup(request):
    return render(request, 'signup.html')

def createuser(request):
    msg = ''

    if request.method == 'POST':
        name = request.POST.get('name')
        uname = request.POST.get('uname')
        password = request.POST.get('password')
        
        Users.objects.create(name=name, uname=uname, password=password)

        return render(request, 'login.html',context={'msg':'User created successfully!'})
    return redirect('/signup/')

def loginView(request):
    uname = request.GET.get('user')
    password = request.GET.get('password')
    try:
        user = Users.objects.get(Q(uname=uname)&Q(password=password))
        
    except:
        return render(request, 'login.html', context={'msg':'Invalid username and Password'})
    else:
        return render(request, 'login.html', context={'name':uname})
