from django.shortcuts import render, redirect
from .models import MyUser

def register(request):
    if request.session.get('user_name'):
        return redirect('home')

    if request.method == 'GET':
        return render(request, 'register.html')

    elif request.method == 'POST':
        name     = request.POST.get('name')
        email    = request.POST.get('email')
        password = request.POST.get('password')

        if MyUser.objects.filter(name=name).exists() or MyUser.objects.filter(email=email).exists():
            return render(request, 'register.html', {'msg': 'Name or Email already exists'})

        user = MyUser.objects.create(name=name, email=email, password=password)
        request.session['user_name'] = user.name
        request.session['user_id'] = user.id
        return redirect('home')


def login(request):
    if request.session.get('user_name'):
        return redirect('home')

    if request.method == 'GET':
        return render(request, 'login.html')

    elif request.method == 'POST':
        email    = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = MyUser.objects.get(email=email, password=password)
            request.session['user_name'] = user.name
            request.session['user_id']   = user.id
            return redirect('home')
        except MyUser.DoesNotExist:
            return render(request, 'login.html', {'msg': 'Wrong email or password'})


def logout(request):
    request.session.flush()
    return redirect('login')


def profile(request):
    if not request.session.get('user_name'):
        return redirect('login')
    user_id = request.session.get('user_id')
    user    = MyUser.objects.get(id=user_id)
    return render(request, 'profile.html', {'user': user})